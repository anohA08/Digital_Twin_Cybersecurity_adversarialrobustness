from replay_attack import ReplayAttack


def test_replay_attack_becomes_active():

    attack = ReplayAttack(
        probability=1.0,
        replay_length=3
    )

    active_values = []

    for i in range(5):

        value, active = attack.attack(i)

        active_values.append(active)

    assert True in active_values


def test_replay_attack_returns_replayed_value():

    attack = ReplayAttack(
        probability=1.0,
        replay_length=3
    )

    attack.attack(10)
    attack.attack(20)

    value, active = attack.attack(30)

    assert active is True
    assert value == 10
