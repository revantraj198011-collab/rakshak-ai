import express from "express";
import { chromium } from "playwright";
import { z } from "zod";

const app = express();
app.use(express.json({ limit: "128kb" }));

const requestSchema = z.object({
  url: z.string().url()
});

app.get("/health", (_req, res) => {
  res.json({ status: "ok" });
});

app.post("/sandbox/analyze", async (req, res) => {
  const parsed = requestSchema.safeParse(req.body);
  if (!parsed.success) {
    return res.status(400).json({ detail: "Invalid URL" });
  }

  const telemetry = await analyzeUrl(parsed.data.url);
  return res.json(telemetry);
});

async function analyzeUrl(url) {
  const redirectChain = [url];
  const dnsRequests = new Set();
  const detectedDownloads = [];
  const javascriptEvents = [];
  const browser = await chromium.launch({
    headless: true,
    chromiumSandbox: true,
    args: [
      "--disable-dev-shm-usage",
      "--disable-extensions",
      "--disable-file-system",
      "--disable-notifications",
      "--deny-permission-prompts",
      "--no-first-run"
    ]
  });

  try {
    const context = await browser.newContext({
      permissions: [],
      javaScriptEnabled: true,
      acceptDownloads: false,
      bypassCSP: false,
      userAgent: "RakshakAI-Sandbox/0.1"
    });
    await context.grantPermissions([]);
    const page = await context.newPage();

    page.on("request", request => {
      try {
        dnsRequests.add(new URL(request.url()).hostname);
      } catch {
        // Ignore non-URL protocol internals.
      }
    });
    page.on("download", download => {
      detectedDownloads.push(download.suggestedFilename());
    });
    page.on("framenavigated", frame => {
      if (frame === page.mainFrame()) {
        const current = frame.url();
        if (current && redirectChain[redirectChain.length - 1] !== current) {
          redirectChain.push(current);
        }
      }
    });
    page.on("dialog", dialog => {
      javascriptEvents.push(`dialog:${dialog.type()}`);
      dialog.dismiss().catch(() => undefined);
    });

    await page.goto(url, { waitUntil: "domcontentloaded", timeout: 10000 }).catch(error => {
      javascriptEvents.push(`navigation_error:${error.name}`);
    });
    await page.waitForTimeout(1200);

    const finalUrl = page.url();
    const metadata = await page.evaluate(() => ({
      title: document.title,
      forms: document.forms.length,
      passwordInputs: document.querySelectorAll("input[type='password']").length,
      links: document.links.length
    })).catch(() => ({ title: "", forms: 0, passwordInputs: 0, links: 0 }));

    const screenshot = `evidence://${Buffer.from(finalUrl).toString("base64url")}.png`;
    const behaviorScore = scoreBehavior(finalUrl, metadata, detectedDownloads, javascriptEvents);

    return {
      final_url: finalUrl,
      redirect_chain: redirectChain,
      screenshot,
      detected_downloads: detectedDownloads,
      dns_requests: [...dnsRequests],
      page_metadata: metadata,
      javascript_events: javascriptEvents,
      behavior_score: behaviorScore
    };
  } finally {
    await browser.close();
  }
}

function scoreBehavior(finalUrl, metadata, downloads, events) {
  let score = 0;
  const lowered = finalUrl.toLowerCase();
  if (metadata.passwordInputs > 0) score += 2;
  if (metadata.forms > 0) score += 1;
  if (downloads.length > 0 || lowered.endsWith(".apk")) score += 3;
  if (events.some(event => event.includes("dialog"))) score += 1;
  if (["kyc", "verify", "login", "upi", "wallet"].some(term => lowered.includes(term))) score += 1.5;
  return Math.min(10, Number(score.toFixed(1)));
}

const port = Number(process.env.PORT || 8080);
app.listen(port, () => {
  console.log(`Rakshak sandbox service listening on ${port}`);
});
