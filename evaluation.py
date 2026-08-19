class DetectorEvaluation:

    def __init__(self):
        self.tp = 0
        self.fp = 0
        self.tn = 0
        self.fn = 0

    def update(self, actual_attack, detected_attack):

        if actual_attack and detected_attack:
            self.tp += 1

        elif actual_attack and not detected_attack:
            self.fn += 1

        elif not actual_attack and detected_attack:
            self.fp += 1

        else:
            self.tn += 1

    def statistics(self):

        accuracy = (
            (self.tp + self.tn)
            / max(1, self.tp + self.fp + self.tn + self.fn)
        )

        precision = (
            self.tp
            / max(1, self.tp + self.fp)
        )

        recall = (
            self.tp
            / max(1, self.tp + self.fn)
        )

        f1 = (
            2 * precision * recall
            / max(1e-9, precision + recall)
        )

        return {
            "TP": self.tp,
            "FP": self.fp,
            "TN": self.tn,
            "FN": self.fn,
            "Accuracy": accuracy,
            "Precision": precision,
            "Recall": recall,
            "F1 Score": f1,
        }