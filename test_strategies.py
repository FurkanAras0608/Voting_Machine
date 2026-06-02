from voting_machine import Majority_Based_Strategy , Max_Confidence_Based_Strategy, Confidence_Based_Weighted_Strategy, False_Negative_Based_Strategy, Threshold_Based_Strategy , Prediction

def test_majority_based_strategy():
    strategy = Majority_Based_Strategy()
    predictions_list = [Prediction(model_name= "Efficient_Net_B3_Voter", predicted_class= "mel", confidence = 0.8), 
                        Prediction(model_name= "Mock_Voter_1", predicted_class= "nv", confidence = 0.6), 
                        Prediction(model_name= "Mock_Voter_2", predicted_class= "nv", confidence = 0.7)]
    result = strategy.vote(predictions_list)

    assert result.model_name == 'Majority_Based_Strategy'

    assert result.predicted_class == 'nv'

    assert result.confidence == round(2/3,2)





def test_max_confidence_based_strategy():
    strategy = Max_Confidence_Based_Strategy()
    predictions_list = [Prediction(model_name= "Efficient_Net_B3_Voter", predicted_class= "mel", confidence = 0.8), 
                        Prediction(model_name= "Mock_Voter_1", predicted_class= "nv", confidence = 0.6), 
                        Prediction(model_name= "Mock_Voter_2", predicted_class= "nv", confidence = 0.7)]
    result = strategy.vote(predictions_list)
    assert result.model_name == 'Efficient_Net_B3_Voter'

    assert result.predicted_class == 'mel'

    assert result.confidence == 0.8





def test_confidence_based_weighted_strategy():
    strategy = Confidence_Based_Weighted_Strategy()
    predictions_list = [Prediction(model_name= "Efficient_Net_B3_Voter", predicted_class= "mel", confidence = 0.8), 
                        Prediction(model_name= "Mock_Voter_1", predicted_class= "nv", confidence = 0.6), 
                        Prediction(model_name= "Mock_Voter_2", predicted_class= "nv", confidence = 0.7)]
    result = strategy.vote(predictions_list)

    assert result.model_name == 'Confidence_Based_Weighted_Strategy'

    assert result.predicted_class == 'nv'

    assert result.confidence == round(1.3/2.1,2)





def test_false_negative_based_strategy():
    strategy = False_Negative_Based_Strategy()
    predictions_list = [Prediction(model_name= "Efficient_Net_B3_Voter", predicted_class= "mel", confidence = 0.4), 
                        Prediction(model_name= "Mock_Voter_1", predicted_class= "nv", confidence = 0.6), 
                        Prediction(model_name= "Mock_Voter_2", predicted_class= "bkl", confidence = 0.7)]
    result = strategy.vote(predictions_list)

    assert result.model_name == 'Efficient_Net_B3_Voter'

    assert result.predicted_class == 'mel'

    assert result.confidence == 0.4






def test_threshold_based_strategy():
    strategy = Threshold_Based_Strategy()
    predictions_list = [Prediction(model_name= "Efficient_Net_B3_Voter", predicted_class= "mel", confidence = 0.85), 
                        Prediction(model_name= "Mock_Voter_1", predicted_class= "nv", confidence = 0.6), 
                        Prediction(model_name= "Mock_Voter_2", predicted_class= "nv", confidence = 0.7)]
    result = strategy.vote(predictions_list)

    assert result.model_name == 'Efficient_Net_B3_Voter'

    assert result.predicted_class == 'mel'

    assert result.confidence == 0.85


