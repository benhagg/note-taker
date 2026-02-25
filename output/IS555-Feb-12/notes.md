# Transcript

maybe get some predictions from it.  And we won't go too much further than that,  but I do think it's helpful to have some intuitions.  At a really high level, a model is a thing,  a mathematical representation of a situation  in the real world where we can take inputs,  we can figure out how those inputs tend to be related,  and then using some math and some statistics,  we can produce a prediction.  So whether that's socioeconomic status, age, income,  et cetera, predicting someone's income, bracket,  or maybe pathological GPA, SAT score,  maybe a really rough approximation  or whether somebody accepted or is successful in college.  Pretty bad test, frankly, all things considered,  but we all do it, and it's one of the ways  that we try to predict, you know,  how we'll success, because of the sorts of things  where we can use a representation  of a real-world situation to try  to predict something useful.  Now, to gain a little bit of hands-on intuition  about this, we're gonna do two things.  The first is this, and I want to just take five minutes  and have you work through this operation  that I call manual model training.  In our, oh, I mean, push this, did I push this?  No, okay, should I go over to that, how about that?  No, sorry, there it is, push, done.  Okay, now pull, down, changes.  As you pull those down, you are going to find a file  like this.  The scenario here is a hyper-simplified  loan prediction scenario, where we have a bit of data.  We have an outcome that we're trying to build a model for.  That outcome is loan status, whether someone,  whether the bank had to write off that loan  because the person didn't pay it back  or whether it was paid off, and a good loan,  the parent would get a lot of write-offs,  these scenario positions.  We have a bit of information, two columns worth,  of very simple data, and the goal here is for you  to just look at the set of rules  and maybe come up with some rules.  I've got all these functions pre-built for you  that just sort of explain what they're doing.  Basically you've got data, you've got a loss function,  you don't have to edit this, but this is the way  that we think about model training.  And then based on a set of rules,  our sort of model that we're building,  for example, the example rule in here is,  as you look at this data, anytime that the stable job column,  meaning do they or do they not have a stable job,  anytime that stable job in one,  the rule in here is predict that they will pay off the loan.  Does that make sense?  So this case when statement is this case statement,  if you've used it so far,  if you haven't, this is about done in categories.  And the idea here is I want you to just look like manually  with your eyes, look at this data.  It's kind of handy to look at it like this,  actually, you've got a group of loans that are paid off  and a group here.  See if you can think of a rule or two or three  to add to this case statements,  such that when you apply the rules,  your calculated loss is improved.  Oops, a lot of shit.  I'll show you what we're doing here.  When you run this calculate loss,  your loss, the loss function,  what it's doing is it's saying given the set of rules  that is applied and you're up in your applied rule logic,  given that set of rules,  you get 30% incorrect or 20% incorrect.  Or maybe 50% incorrect.  The objective when we train a model  is to minimize this loss function.  This is the language that we use  when we do model training.  Now, your humans and your job  is just to your best with a couple of simple rules.  I just want you to think in the way  that these algorithms are thinking,  for the accident is a really useful accent  for you to understand what's happening behind the scenes  with far more than what's math.  You would go to train a model.  Does the task here make sense?  See if you can come up with a way  to minimize this loss, less than 30%.  Come up with some rules that'll get you higher accuracy.  You are in correct predictions.  This task being sense.  Are you excited to end the train  and you cheat for a model?  Kind of like you've seen.  Okay, take five minutes.  See how and you can cheat if you want.  That's all I'm saying.  You've got columns available to you and you've got rules.  See if you can minimize the loss.  And I'll give you five or six minutes  to talk to you.  Using whatever means necessary.  Okay, on your mark, get set, train.  I mean, you can work on your own if you want.  You're in all those, you know, just make a friend.  Okay.  Mess around.  Running until it gets less score, please.  like, vision two, that we can have a change, right?  And the two we can be considerate.  I was just, Steve will grab a note that  the paragraph is dead, no job.  Words, 10% or something?  Yeah, that's right.  Okay, okay.  Please.  Thank you very much for your time.  Thank you very much for your time.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.  Thank you very much.

# Summary

**Model Training**

- A model is a mathematical representation of a real-world situation, used to make predictions based on inputs and statistical analysis.
  - Examples: Predicting socioeconomic status, age, income, loan status, etc.

**Types of Algorithms**

- In this context, the algorithm used is a manual, rule-based model for a simplified loan prediction scenario.
- More complex algorithms include machine learning models (supervised, unsupervised, reinforcement learning) and deep learning models.

**Initial Model Training Vocabulary**

- Data: The input provided to the model for analysis.
- Loss function: A measure of how inaccurate a model's predictions are. In this context, it calculates the percentage of incorrect loan predictions.
  - Objective during training is to minimize the loss function.
- Rules: Set of conditions that determine the model's output based on the input data.
- Case statement: A programming construct that tests multiple conditions and executes corresponding actions based on the results.

**Manual Model Training Example**

- The task is to create rules for a simplified loan prediction scenario with two columns of data (stable job, loan status).
  - Minimize loss function to increase accuracy and reduce percentage of incorrect loan predictions.
- Users are encouraged to think like an algorithm to understand the process behind model training.
  - This can help in understanding more complex models in the future.

# Notes

Class Notes: Model Training

1. **Understanding Models**
   - A model is a mathematical representation that predicts outcomes based on inputs and statistical analysis. Examples include predicting socioeconomic status, age, income, loan status, etc.

2. **Types of Algorithms**
   - In this context, we'll discuss manual, rule-based models for simplified loan prediction scenarios.
   - More complex algorithms include machine learning models (supervised, unsupervised, reinforcement learning) and deep learning models.

3. **Initial Model Training Vocabulary**
   - **Data**: The input provided to the model for analysis.
   - **Loss Function**: A measure of how inaccurate a model's predictions are, calculated as the percentage of incorrect loan predictions. The objective during training is to minimize the loss function.
   - **Rules**: A set of conditions that determine the model's output based on the input data.
   - **Case Statement**: A programming construct used to test multiple conditions and execute corresponding actions based on results.

4. **Manual Model Training Example**
   - Create rules for a simplified loan prediction scenario with two columns of data (stable job, loan status).
   - Minimize the loss function to increase accuracy and reduce the percentage of incorrect loan predictions.
   - Think like an algorithm to understand the process behind model training, which can help in understanding more complex models in the future.
