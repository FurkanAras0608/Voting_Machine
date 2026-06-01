from random import random
from abc import ABC, abstractmethod

skin_classes = ["akiec","bcc","bkl","df","mel","nv","vasc"]

class Base_Voter(ABC):
    @abstractmethod
    def predict_result(self, image):
        pass


class Efficient_Net_B3_Voter(Base_Voter):
    def __init__(self,):
        pass
    def predict_result(self, image):
        pass


class Mock_Voter_1(Base_Voter):
    def __init__(self,):
        pass
    def predict_result(self, image):

        self.classes = skin_classes

        return Prediction("Mock_Voter_1", random.choice(self.classes), round(random.uniform(0.5, 0.99), 2))


class Mock_Voter_2(Base_Voter):
    def __init__(self,):
        pass
    def predict_result(self, image):

        self.classes = skin_classes

        return Prediction("Mock_Voter_2", random.choice(self.classes), round(random.uniform(0.5, 0.99), 2))


class Ensemble_Strategy(ABC):

    def __init__(self):
        pass
    
    @abstractmethod
    def vote(self, predictions_list):
        pass

class Majority_Based_Strategy(Ensemble_Strategy):
    def __init__(self):
        pass
    def vote(self, predictions_list):

        class_counts = {}

        for prediction in predictions_list:
            if prediction.predicted_class in class_counts:
                class_counts[prediction.predicted_class] += 1
            else:
                class_counts[prediction.predicted_class] = 1

        best_class = None
        max_count = 0

        for predicted_class, count in class_counts.items():
            if count > max_count:
                max_count = count
                best_class = predicted_class

        if list(class_counts.values()).count(max_count) > 1:
            return Confidence_Based_Weighted_Strategy().vote(predictions_list)

        return Prediction("Majority_Based_Strategy", best_class, round(max_count / len(predictions_list), 2))

class Max_Confidence_Based_Strategy(Ensemble_Strategy):
    def __init__(self):
        pass
    def vote(self, predictions_list):

        best_prediction = predictions_list[0]

        for prediction in predictions_list:
            if prediction.confidence > best_prediction.confidence:
                best_prediction = prediction

        return best_prediction

class Confidence_Based_Weighted_Strategy(Ensemble_Strategy):
    def __init__(self):
        pass
    def vote(self, predictions_list):
        class_weights = {}

        for prediction in predictions_list:
            if prediction.predicted_class in class_weights:
                class_weights[prediction.predicted_class] += prediction.confidence
            else:
                class_weights[prediction.predicted_class] = prediction.confidence
            

        best_class = None
        best_confidence = 0

        for predicted_class, confidence in class_weights.items():
            if confidence > best_confidence:
                best_confidence = confidence
                best_class = predicted_class

        total_confidence = sum(class_weights.values())
        if total_confidence > 0:
            best_confidence = best_confidence / total_confidence
        
        return Prediction("Confidence_Based_Weighted_Strategy", best_class, round(best_confidence, 2))

class False_Negative_Based_Strategy(Ensemble_Strategy):
    def __init__(self):
        pass
    def vote(self, predictions_list):

        for prediction in predictions_list:

            if prediction.model_name == "Efficient_Net_B3_Voter" and prediction.predicted_class == "mel":

                return prediction

        return Confidence_Based_Weighted_Strategy().vote(predictions_list)

class Threshold_Based_Strategy(Ensemble_Strategy):
    def __init__(self):
        pass
    def vote(self, predictions_list):
        threshold = 0.85

        for prediction in predictions_list:
            if prediction.confidence >= threshold:
                return prediction

        return Confidence_Based_Weighted_Strategy().vote(predictions_list)


class Voting_Result:
    def __init__(self,majority_result,max_confidence_result, confidence_result, false_negative_result, threshold_result):

        self.majority_result = majority_result
        self.max_confidence_result = max_confidence_result
        self.confidence_result = confidence_result
        self.false_negative_result = false_negative_result
        self.threshold_result = threshold_result

class Voting_Machine:
    def __init__(self):
        
        self.Efficient_Net_B3_Voter = Efficient_Net_B3_Voter()
        self.Mock_Voter_1 = Mock_Voter_1()
        self.Mock_Voter_2 = Mock_Voter_2()

        self.Majority_Based_Strategy = Majority_Based_Strategy()
        self.Max_Confidence_Based_Strategy = Max_Confidence_Based_Strategy()
        self.Confidence_Based_Weighted_Strategy = Confidence_Based_Weighted_Strategy()
        self.False_Negative_Based_Strategy = False_Negative_Based_Strategy()
        self.Threshold_Based_Strategy = Threshold_Based_Strategy()


    def get_predictions(self,image):

        predictions = []
        predictions.append(self.Efficient_Net_B3_Voter.predict_result(image))
        predictions.append(self.Mock_Voter_1.predict_result(image))
        predictions.append(self.Mock_Voter_2.predict_result(image))

        return predictions

    def strategy_comparisor(self,image):

        predictions = self.get_predictions(self,image)

        strategy = []

        strategy.append(self.Majority_Based_Strategy.vote(predictions))
        strategy.append(self.Max_Confidence_Based_Strategy.vote(predictions))
        strategy.append(self.Confidence_Based_Weighted_Strategy.vote(predictions))
        strategy.append(self.False_Negative_Based_Strategy.vote(predictions))
        strategy.append(self.Threshold_Based_Strategy.vote(predictions))

        return Voting_Result(strategy[0], strategy[1], strategy[2], strategy[3])




class Prediction:
    def __init__(self,model_name,predicted_class,confidence):
        self.model_name = model_name
        self.predicted_class = predicted_class
        self.confidence = confidence

