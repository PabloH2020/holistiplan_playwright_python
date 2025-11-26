# Holistiplan Homework

### Pablo's Resolution
This repository has been adjusted and Test files have been added following the received instructions.

Reason for selection:
I have selected Playwright to build the most important tests, that were built after having detected the main bugs from manual testing.
I've chosen Playwright for the automation cases creation mainly due to the ease of use for testing across different browsers, with a firm and broad community supporting the functionalities and easy to scale if we need to use different languages. Also it's my main automation tool for the flexibility it provides.
Layout:
The project layout is composed of different tests located on 'tests/' folder , random data generation created within the files of 'data/' folder with generate_fake_user function, and pytest configuration adjusted on pyproject.toml file to run on 2 different browsers and using localhost:8000 ad default base url.
Tests:
- On test_home_page.py file , there are 3 test cases that correspond to the scenarios: TypeError in the Bonus History API, NaN error due to component not loading props correctly, and height of the reward boxes 
- On test_register.py file , I've added the simulation of a user register with randomly created data
- On test_about_page.py, I've added a validation for the About page functionality

I've configured TypeError in the Bonus History API to run Only with chromium browser, to show a different option.

As first measure add the references that were considered for manual testing:

- The details and explanation for the entire test reasoning are set in the next page: https://docs.google.com/document/d/1RT-gfMlVVT7cRuw1TSnmqD3vuu-EVYK3dCSZ-fxjjl8/edit?usp=sharing

- I have created a simple Trello Board with the simulation of an entire Software Development Life Cycle. I have detected the main bugs with some Exploratory Testing and you can find all bug details on https://docs.google.com/spreadsheets/d/1ukCqlGwWrtGsnrL4dclFCEmuuOW4WvTsszlIUATZi-k/edit?usp=sharing .

- For each one of the bugs, a task has been created and added to the Trello board. You can access with the next collaboration invitation: https://trello.com/invite/b/69249d5cfdebe580614b4171/ATTIea5ef906108cb975c32043e73627cadaBA76A03F/holistiplan-board 




What was left to be completed?
I would've liked to use more time for the creation of an interface to validate randomly created data.
I would've liked to take more time to implement a pattern like Page Object Model
I would've liked to display the results in a better manner like using Allure or another library

Installation:

The Vite dev server will automatically run in docker when started with the local.yml configuration.

```sh
docker-compose -f local.yml up --build -d
```
- Validate the correct installation of Playwright library and browsers, as well as Faker and Pytest.
- All the test cases can be run with ‘pytest’ command together with the already constructed test_merge_production_dotenvs_in_dotenv.py . 
- They can also be run individually with examples such as: pytest tests/test_register.py





-------------------------------------------------------------------------------------------------

## Instructions received
Welcome to holistiplan's example rewards take home project!

## Basic Commands

### Running the site

This app integrates with a Vue frontend located in `vue_frontend`.

##### With Docker

The Vite dev server will automatically run in docker when started with the local.yml configuration.

```sh
docker-compose -f local.yml up --build -d
```

Once the docker containers are up, you can visit the site at http://localhost:3000

### Setting Up Your Users

A default user has already been created with the following credentials:

- _Email_: `someone@holistiplan.com`
- _Password_: `bfx!wkp3zve3WUX*guq`

To create another **normal user account** (if you need to), just go to Sign Up and fill out the form. Once you submit it,
you'll see a "Verify Your E-mail Address" page. Go to your docker desktop holistiplan/django container log output
to see a simulated email verification message. Copy the link into your browser. Now the user's email should be
verified and ready to go.


## Instructions
This task is simply intended to give us a look at how you would test a simple project and document what you find.  The assignment has a time cap of 4 hours as we do not what to monopolize your personal time. Additionally, this time does not need to be done in one large block.

For this exercise you will be required to do two tasks:

### Manual Testing

First, we would like you to spend some time in the UI. Do some exploratory testing. We have left some bugs for you to find. Make sure you go through the system to find these bugs. After you are satisfied document your findings including the following:

- Name of the bug
- What is happening?
- How do you reproduce it?
- Your thoughts on how severe it is. There is no scale here just looking for how you articulate.

The findings should be directed at developers who might have written the system.

### Automated Testing

Next, we would like to see you write some automated test. While we would prefer any coding to be done in Python, you may choose your testing library (e.g. Selenium, Cyprus, Playwright).

Your goal will be to pick which parts of the user experience need to be tested most and automate them. You do not need to test the whole site. Just pick a couple areas you feel are most important

## Deliverables

The final deliverable should be a repo you create with the following:

- The documentation from the Manual Testing. Please use markdown or text for this.
- Any code for the automated testing
- Readme on how to build/run the automated testing
- Documentation from the automated testing task. Also markdown.

Please make sure to reach if you have any questions.

