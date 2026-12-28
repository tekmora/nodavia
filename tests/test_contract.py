"""Executable examples for the proposed lease contract. No workstation access."""

import csv
from pathlib import Path
import unittest


def transition(current, event, offer, lease):
    """Model the observable result of one input. Rejections preserve state."""
    state, epoch, owner = current
    if event == "offer" and state == "offline" and offer > epoch and not lease:
        return "available", offer, ""
    if offer != epoch:
        return None
    if event == "accept" and lease:
        if state == "available" or (state == "busy" and lease == owner):
            return "busy", epoch, lease
    if event in {"expire", "withdraw"} and lease == owner:
        if state == "available":
            return "offline", epoch, ""
        if state == "busy":
            return "draining", epoch, owner
    if lease and lease == owner:
        if event == "renew" and state == "busy":
            return current
        if event == "release" and state in {"busy", "draining"}:
            return "offline", epoch, ""
    return None


class LeaseExamples(unittest.TestCase):
    def test_examples(self):
        states = {}
        path = Path(__file__).resolve().parents[1] / "docs" / "lease.csv"
        with path.open(encoding="utf-8", newline="") as stream:
            for index, row in enumerate(csv.DictReader(stream), 2):
                key = row["scenario"], row["device"]
                current = states.get(key, ("offline", 0, ""))
                result = transition(current, row["event"], int(row["offer"]), row["lease"])
                with self.subTest(line=index):
                    self.assertEqual(row["expected"], result[0] if result else "reject")
                states[key] = result or current
        self.assertEqual({name for name, _ in states}, {"normal", "expired", "lost"})

    def test_unrelated_events_cannot_free_a_busy_device(self):
        state = ("busy", 7, "a")
        for event, epoch, owner in [("release", 6, "a"), ("release", 7, "b"),
                                    ("offer", 8, ""), ("accept", 7, ""), ("unknown", 7, "a")]:
            with self.subTest(event=event, epoch=epoch, owner=owner):
                self.assertIsNone(transition(state, event, epoch, owner))
        self.assertEqual(transition(state, "renew", 7, "a"), state)

    def test_replay_cannot_revive_a_withdrawn_offer(self):
        self.assertIsNone(transition(("offline", 5, ""), "offer", 5, ""))
        self.assertIsNone(transition(("draining", 5, "a"), "accept", 5, "a"))
        self.assertEqual(transition(("available", 5, ""), "withdraw", 5, ""),
                         ("offline", 5, ""))
