from pathlib import Path

from phishing_classifier import predict, train


def test_classifier_trains_and_predicts(tmp_path: Path) -> None:
    model_path = tmp_path / "model.joblib"
    train(Path("data/samples/scam_messages.csv"), model_path)
    result = predict("KYC expires now verify at fake bank link", model_path)
    assert 0 <= result.probability <= 1
