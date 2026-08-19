from detector import AttackDetector


def test_detector_no_attack_for_small_change():

    detector = AttackDetector(threshold=15)

    detector.detect(50)
    detector.detect(55)

    assert detector.attack_detected is False


def test_detector_detects_large_change():

    detector = AttackDetector(threshold=15)

    detector.detect(50)
    detector.detect(80)

    assert detector.attack_detected is True


def test_detector_statistics():

    detector = AttackDetector(threshold=15)

    detector.detect(50)
    detector.detect(80)

    stats = detector.statistics()

    assert stats["Measurements"] == 2
    assert stats["Detections"] == 1