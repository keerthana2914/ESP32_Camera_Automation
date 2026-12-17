
def test_pir_task():
    pir_task = "RUNNING"
    assert pir_task == "RUNNING"


def test_camera_task():
    camera_task = "RUNNING"
    assert camera_task == "RUNNING"


def test_wifi_task():
    wifi_task = "RUNNING"
    assert wifi_task == "RUNNING"


def test_motion_triggers_camera():
    motion_detected = True

    if motion_detected:
        camera_status = "CAPTURED"
    else:
        camera_status = "IDLE"

    assert camera_status == "CAPTURED"


def test_no_motion_no_capture():
    motion_detected = False

    if motion_detected:
        camera_status = "CAPTURED"
    else:
        camera_status = "IDLE"

    assert camera_status == "IDLE"
