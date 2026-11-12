from support_queue import simulate


def test_normal_arrival():
    result = simulate([
        "arrive Ali",
        "status"
    ])

    assert result[-1] == "VIP: [] | Normal: ['Ali']"


def test_vip_arrival():
    result = simulate([
        "arrive Sara vip",
        "status"
    ])

    assert result[-1] == "VIP: ['Sara'] | Normal: []"


def test_vip_priority():
    result = simulate([
        "arrive Ali",
        "arrive Sara vip",
        "serve"
    ])

    assert result[-1] == "served Sara from VIP"


def test_normal_served_when_vip_empty():
    result = simulate([
        "arrive Ali",
        "serve"
    ])

    assert result[-1] == "served Ali from normal"


def test_serve_empty_queues():
    result = simulate(["serve"])

    assert result == ["idle"]


# 6. Leave from VIP queue
def test_leave_vip():
    result = simulate([
        "arrive Sara vip",
        "leave Sara",
        "status"
    ])

    assert result[-1] == "VIP: [] | Normal: []"


def test_leave_normal():
    result = simulate([
        "arrive Ali",
        "leave Ali",
        "status"
    ])

    assert result[-1] == "VIP: [] | Normal: []"


def test_leave_nonexistent_person():
    result = simulate([
        "leave Reza"
    ])

    assert result == ["Reza not in queue"]


def test_normal_served_after_three_vip_services():
    result = simulate([
        "arrive Ali",
        "arrive V1 vip",
        "arrive V2 vip",
        "arrive V3 vip",
        "arrive V4 vip",
        "serve",
        "serve",
        "serve",
        "serve"
    ])

    assert result[-1] == "served Ali from normal"


def test_vip_priority_after_fairness():
    result = simulate([
        "arrive Ali",
        "arrive V1 vip",
        "arrive V2 vip",
        "arrive V3 vip",
        "arrive V4 vip",
        "serve",
        "serve",
        "serve",
        "serve",
        "serve"
    ])

    assert result[-1] == "served V4 from VIP"

def test_fairness_counter_resets():
    result = simulate([
        "arrive Ali",
        "arrive Bob",
        "arrive V1 vip",
        "arrive V2 vip",
        "arrive V3 vip",
        "arrive V4 vip",
        "arrive V5 vip",

        "serve",
        "serve",
        "serve",
        "serve",
        "serve",
        "serve",
    ])

    assert result[-3:] == [
        "served Ali from normal",
        "served V4 from VIP",
        "served V5 from VIP",
    ]


def test_empty_event():
    try:
        simulate([""])
        assert False, "Expected ValueError"
    except ValueError:
        assert True


def test_invalid_event():
    try:
        simulate(["unknown Ali"])
        assert False, "Expected ValueError"
    except ValueError:
        assert True


def test_invalid_arrival():
    try:
        simulate(["arrive Ali guest"])
        assert False, "Expected ValueError"
    except ValueError:
        assert True