&#x09;						VOTING MACHINE FOR ENSEMBLE LEARNING               Furkan Aras





**1- Project Overview**



&#x09;I intend to create a voting machine system for an ensemble learning mechanism. I am creating this system specifically for my own skin analysis project. In that project i am training AI models to make them be able to differentiate the differences between benign and malignant tissues. I reached an accuracy rate of %86 but for to go further i will need to use different machine learning models and make a voting system for different situations. I only have one ready model that is trained so i will use that model and two mock models that will generate random predictions. This will allow me to test if my ensemble learning model will work perfectly with the 5 different strategies that i will create. With these models and strategies i will make voting systems for different kind of situations and try to improve the skin analysis system.





**2- Class Hierarchy**



&#x09;In this section i will talk about the class hierarchy that i will create. I will create these classes:





* **Base\_Voter:** This is the abstract base class for the models. It defines an abstract predict result function which forces every child class to have a function like that in itself.
* **Efficient\_Net\_B3\_Voter:** This class is for the trained model which we have got %86 accuracy. This is child to Base\_Voter. So it has a predict\_result function in it.
* **Mock\_Voter\_1:** This class represents a mock model. It will give random results and it is child to Base\_Voter. So it has a predict\_result function in it.
* **Mock\_Voter\_2:** This class represents another mock model. It will give random results and it is child to Base\_Voter. So it has a predict\_result function in it.
* **Ensemble\_Strategy:** This is the abstract base class for the strategies. It forces every child class to define a vote method in it.
* **Majority\_Based\_Strategy:** This is a child to the Ensemble\_Strategy class. So it has a vote method in it. This class defines the logic of the majority based strategy
* **Max\_Confidence\_Based\_Strategy:** This is a child to the Ensemble\_Strategy class. So it has a vote method in it. This class defines the logic of the max confidence based strategy
* **Confidence\_Based\_Weighted\_Strategy:** This is a child to the Ensemble\_Strategy class. So it has a vote method in it. This class defines the logic of the confidence based weighted strategy
* **False\_Negative\_Based\_Strategy:** This is a child to the Ensemble\_Strategy class. So it has a vote method in it. This class defines the logic of the false negative based strategy
* **Threshold\_Based\_Strategy:** This is a child to the Ensemble\_Strategy class. So it has a vote method in it. This class defines the logic of the threshold based strategy
* **Voting\_Result:** This class actually collects and pack all the results from different strategies in a place. With this we will be able to see and make experiments about the strategies.
* **Voting\_Machine:** This is the main system. All the processes will start from this class.
* **Prediction:** This class is made for to collect the prediction results in a single place.





**3-Design Patterns**



&#x09;I will use strategy design pattern in my project. Voting machine will only call the vote method that is made an abstract method in the Ensemble\_Strategy base class. After that all the process will work on its own. Voting machine will not need to know which logic and what mathematical formulas should be used. These will be handles in strategy classes that is child to the Ensemble\_Strategy.

