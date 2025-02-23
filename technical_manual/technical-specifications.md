

# **CSC1049**

# **Anaid Security**

## [**Diana Williams Oshun**](mailto:diana.williams26@mail.dcu.ie)**, 23101961**  
## [**Diana Eze**](mailto:diana.eze2@mail.dcu.ie)**, 22418194**

## **Technical Specification Document**

**Version: 1**	**Date: 02/21/2025**

# **Table of Contents**

[**1\. Introduction  4**](#1.-introduction)	

[**1.1 Overview  4**](#heading=)	

[**1.2 Glossary  4**](#heading=)	

[**2\. System Architecture  5**](#2.-system-architecture)	

[**2.1 System overview  5**](#2.1-system-overview)	

[**2.2. Web Application	5**](#2.2.-web-application)

[**2.2.1 Models Module  6**](#2.2.1-models-module)	

[**2.2.2 Views Module  6**](#2.2.2-views-module)	

[**2.2.3 Templates Module  6**](#2.2.3-templates-module)	

[**2.2.4 Controller Module  6**](#2.2.4-controller-module)	

[**2.3. Chrome Extension	6**](#2.3.-chrome-extension)

[**2.3.1 Popup Interface	6**](#2.3.1-popup-interface)

[**2.3.2 Popup logic	6**](#2.3.2-popup-logic)

[**2.3.3 Background Service Worker	6**](#2.3.3-background-service-worker)

[**2.3.4 Extension Configuration  7**](#2.3.4-extension-configuration)	

[**3\. High-Level Design  7**](#3.-high-level-design)	

[**3.1 System Components  7**](#3.1-system-components)	

[**3.2. Data Collection module	7**](#3.2.-data-collection-module)

[**3.2.1 Web scraping component	7**](#3.2.1-web-scraping-component)

[**3.2.2 Extension integration component	7**](#3.2.2-extension-integration-component)

[**3.3. User management module	7**](#3.3.-user-management-module)

[**3.3.1 Authentication component	7**](#3.3.1-authentication-component)

[**3.3.2 Profile management component	7**](#3.3.2-profile-management-component)

[**3.3.3 App collection component  8**](#3.3.3-app-collection-component)	

[**3.4 App Analysis Module  8**](#3.4-app-analysis-module)	

[**3.4.1 Risk Assessment component  8**](#3.4.1-risk-assessment-component)	

[**3.4.2 Category Analysis component  8**](#3.4.2-category-analysis-component)	

[**3.5 Frontend Interface  8**](#3.5-frontend-interface)	

[**3.5.1 Browse interface  8**](#3.5.1-browse-interface)	

[**3.5.2 App Details view	8**](#3.5.2-app-details-view)

[**3.5.3 Profile Dashboard	8**](#3.5.3-profile-dashboard)

[**3.5.4 Search and Filter functionality	8**](#3.5.4-search-and-filter-functionality)

[**3.6 Data Flows	8**](#3.6-data-flows)

[**3.6.1 User \- URL Input \- Web Scraper \- Analysis \-  Database \- Frontend	8**](#3.6.1-user---url-input---web-scraper---analysis---database---frontend)

[**3.6.2 Chrome extension \- extension handler \- analysis \- database \- frontend  9**](#3.6.2-chrome-extension---extension-handler---analysis---database---frontend)	

[**3.6.3 User \- Browse Request \- Database \- Filtered Results  9**](#3.6.3-user---browse-request---database---filtered-results)	

[**3.6.4 user \- authentication \- profile management \- personal app collection  9**](#3.6.4-user---authentication---profile-management---personal-app-collection)	

[**3.7 Object Models	9**](#3.7-object-models)

[**3.8 Implementation	10**](#3.8-implementation)

[**3.8.1 Database Operations	10**](#3.8.1-database-operations)

[**3.8.2 Security	10**](#3.8.2-security)

[**4\. Problems and Resolution	10**](#4.-problems-and-resolution)

[**4.1 Limitations in Assessing App privacy practices	10**](#4.1-limitations-in-assessing-app-privacy-practices)

[**4.2 Technical Challenges in Data Presentation and platform compatibility	11**](#4.2-technical-challenges-in-data-presentation-and-platform-compatibility)

[**5.Testing	11**](#5.testing)

**[5.1 User Study Group Testing	11](#5.testing)**

**[5.1.1 Methodology	11](#3.8.1-database-operations)**

**[5.1.2 Key Findings	11](#3.8.1-database-operations)**

**[5.1.3 Results	12](#3.8.1-database-operations)**     

**[5.2 Unit Testing	12](#5.testing)**

**[5.3 Integration Testing	12](#5.testing)**

[**6\. Installation Guide	13**](#6.-installation-guide)

[**6.1 Prerequisites	13**](#6.2-setup)

[**6.2 Setup	13**](#6.2-setup)

[**6.2.1 Setup of Django Environment	13**](#6.2.1-setup-of-django-environment)

[**6.2.2 Setup of Chrome Extension	13**](#6.2.2-setup-of-chrome-extension)

[**7. Supporting Information	13**](#6.-installation-guide)

# 

# 1\. Introduction 
## 1.1 Overview 
Anaid Security is a tool to provide transparency about the data collection practices of apps on the apple app store, alerting users to potential risks to their privacy and security. The system’s aim is to enhance user awareness about the risks involved with downloading certain apps via the apple app store by informing users of the implications of the data collection performed by certain apps that focus on highlighting applications that present abnormal or altering data collecting practices. Our aim is to  assist users to make better-informed decisions. <br><br>
The Anaid security system separates and categories data under the labels “high\_risk”, “medium\_risk”, and “low\_risk”.These categories are manually reviewed and updated using the admin interface of the website in accordance with the gdpr definitions on data privacy.<br><br>
 When a request for analysis of an app is processed by the system, the list of data items said app is requesting is reviewed, the type and quantity of data being collected is assessed and compared to others in its same category. the results of this analysis as well as an explanation is returned to the user. The system uses various ways to communicate the data privacy story, a visual measure such as a pie chart and a “risk\_temperature” metaphor are two ways the system relates the privacy and security information in a digestible way. <br><br>
  The system calculates a risk based on the numeric association each level of sensitivity has. Each category of application is also given a risk score, this score is the average score of every app belonging to that category, this score is updated whenever a new app is added to that category. Based on the average risk score for the at category the system can compute the app risk rating, this details how the app ranks in data collection practices as compared to others in its category, this score can be used to highlight abnormal and potentially dangerous data collection practices. <br><br>  
  Anaid Security incorporates a chrome browser extension for real time app assessment while browsing on the app store website this tool also allows the user to analyse apps that are not already in the database. <br><br>
  The Anaid Security web app allows users to manage a collection of apps, facilitating quick and easy retrieval of data and privacy information.These systems work together to enhance user access to app privacy information, ensuring accessibility and transparency. 
  #

## 1.2 Glossary
| **ACRONYM OR TERM**     | **DEFINITION** |
|-------------------------|---------------|
| **Functional Data**     | Data necessary for an app to operate as intended. |
| **Optional Data**       | Data that enhances functionality but is not mandatory. |
| **Invasive Data**       | Data irrelevant to the app’s core purpose, potentially risky if collected. |
| **Risk Temperature**    | Standard deviation of the app’s risk score compared to the average risk score of that app’s category. |
| **Risk Score**          | A numerical indicator of the potential risks based on the sensitivity of the data collected. |
| **GDPR**               | General Data Protection Regulation. |
| **API**                | Application Programming Interface. |
| **Sensitive Data**      | Any personal information that, if accessed or shared without permission, could put your privacy, security, or identity at risk. |
| **Relative Risk Score** | Standard deviation of the app’s risk score compared to the average risk score of that app’s category. |
 
 # 2\. System Architecture  
 ## 2.1 System overview
  Our system is separated into two main subsystems the web application and the chrome extension<br>
    *![](images/system.png) <br> Figure 2.1.1 System Overview Diagram* 
 #

 ## 2.2. Web Application
  The web application runs on Django and follows a Model-View-Controller architecture, the functionality aligns with Django’s Model-Template-View pattern as well the system consists of the following core modules:  
  ### 2.2.1 Models Module
   The models module handles data representation and facilitates interaction with the database table, the main modules are APP, Category, and Data.  
   ### 2.2.2 Views Module 
   The views module handles the business logic and the HTTP requests. It is responsible for receiving chrome extension requests, controlling the user interaction and redirection on the platform. The views module interacts with the database in situations relating to the creation or retrieval of APPs, Categories and Datas. The views module handles the different types of responses used in this system (json, html). The module handles the programmed logic, it used to based the views and the database 
   ### 2.2.3 Templates 
The template module handles the presentation layer of the web app. The templates are used to define the structure and layout of the different webpages. The template module renders the dynamic content provided by the views module. Our system incorporates the controller module as well which handles updating the data for the modules and other functions. 
### 2.2.4 Controller Module 
The controller module is used to handle the business logic, it is responsible for calculating and updating the risk scores. the controller also acts as an intermediary between the views and models be ensuring the correct operations are performed and facilitating the reuse of functions 
## 2.3. Chrome Extension 
The chrome extension of another main frontend attached to the system, it enables users to interact with the backend of the web application while viewing the app store website. the chrome extension consists of the following core modules: 
### 2.3.1 Popup Interface
 index.html servers as the popup interface module. the popup interface provides a user interface to the user to interact with allows users to request for the web app backend  to analyze the information on screen. The popup interface features a button to trigger these actions and a display for the results. 
 ### 2.3.2 Popup logic
  popup.js acts as the systems popup logic module This module handles the user interactions and facilitates communication with the backend. It listens for user actions before scraping the data and sending it to the background service worker to be processed and sent to the web app backend for further operations. This module also handles the display of the results received from the web app.  
### 2.3.3 Background Service Worker
 Background.js is the system’s background service worker. The key responsibilities of this module is to manage the background tasks such as sending and receiving data from the backend of the web application. The background service worker also handles authentication tasks like refreshing tokens. 
 ### 2.3.4 Extension Configuration
  Manifest.json is the systems extension configuration module, this module there to define the chrome extensions metadata and permissions ensuring that the systems configuration is correct. This configuration allows us access to the app store website to perform actions such as script injection for data scraping. 
  # 3\. High-Level Design 
  ## 3.1 System Components
   Anaid Security system consists of interconnecting modules and components that enable scalable data collection, ensures secure user management, and  handles flexible data analysis while processing multiple input methods. <br>
    *![](images/component.png) <br>Figure 3.1.1 Component Diagram* 
#

## 3.2. Data Collection module
###  3.2.1 Web scraping component
 The web scraping component of the system is made up of the following functions: <br>
 scrape\_data() \- this function extracts the data types being requested by the app. <br>
 get\_appid() \- this function is used to search for and return the unique identification of the app. <br>
 get\_cat() \- the function is used to fetch the category of the app. <br>
 get\_app\_name() \- this function retrieves the name of the app.
### 3.2.2 Extension integration component
 The extension integration component consists of the function exstension\_handler(). This function is used to process the data sent by the chrome extension and integrates that data into the system. 
 ## 3.3. User management module
  The systems user management module is made up of the user authentication, profile management, and app collection management modules. 
  ### 3.3.1 Authentication component
   the following function make up the user authentication component: <br>
   UserLoginView \- this function handles the user login <br>
   UserSignupView \- this function handles the user registration <br>
   ### 3.3.2 Profile management component 
the next functions make up the profile management component:<br>
     ProfileView \- this allows the users the manage and update their own profile 
### 3.3.3 App collection component
 add\_up() \- this function allows the users to be able to add apps to a personal collection. 
 ## 3.4 App Analysis Module
  The systems app analysis module focuses on the calculation and updating of  numerical values associated directly and indirectly with the apps. 
### 3.4.1 Risk Assessment component
 calculate\_risk\_score() \- a function of the computer used to compute the individual risk score for a certain app <br>
 calculate\_rel\_risk() \- this function is a part of the risk assessment component and is used to assign the app with a risk score that highlights its position relative to all the other apps in it’s category 
### 3.4.2 Category Analysis component
 calculate\_category\_risk() \- this is the main function of this component and is used to get the average risk score of all the apps in a certain category and assign it to that category.This component is also responsible for updating the average risk score of the category when a new app is added 
## 3.5 Frontend Interface 
### 3.5.1 Browse interface
 browse\_view() \- this is the main functions of the module, it displays a full list of the apps in our database .  It interacts with the browse template to display this information 
### 3.5.2 App Details
 view app\_view() \- this view is used to display detailed information relating to a specific app 
 ### 3.5.3 Profile Dashboard
  This module is responsible for providing users with an overview of all their saved apps as well as the privacy and risk information associated with it. 
  ### 3.5.4 Search and Filter functionality
   the search and filter module encompass all operations that allow the user to view apps based on the category, name and other parameters 
## 3.6 Data Flows 
The following is an illustration of the key data flows in the Anaid security system. 
### 3.6.1 User \- URL Input \- Web Scraper \- Analysis \-  Database \- Frontend 
1. the front end interface receives the user inputted a url form the app store into the web application 
2. the Web scraping component extracts the apps data from the website  
3. the data is sent to the app analysis module and the results and data are both saved to the database 
4. the data and results are sent back to the frontend interface to be displayed to the user  
### 3.6.2  Chrome extension \- extension handler \- analysis \- database \- frontend 
1. the user press the button in the chrome extension 
2. the extension scraps the data from the website and sends it the the extension integration module in the web application 
3. the app analysis module processes the data and updates the database 
4. the data is then sent back to the front end to be displayed to the user 
### 3.6.3 User \- Browse Request \- Database \- Filtered Results
 1. the user requests to browse apps 
 2. the systems receives and filter data from the database 
 3. the results are sent back to the front end to be displayed
 ###  3.6.4 User \- authentication \- profile management \- personal app collection
  1. user login into account 
  2. user   *![](images/flow.png) <br> Figure 3.6 Data Flow Diagram* 
  ## 3.7 Object Models
   the systems organises its objects into the following models:<br><br>
    User: represents a registered user, the model saves attributes such as the username, email, password and saved apps <br><br>
    App: represents the applications available for download on the app store, the model saves the unique id of the app, the data it uses and other relevant information. <br><br>
    Category: the represents the different categories of apps available as defined by the apple app store, the model saves the name of the app the the average risk score of all the apps in the category <br><br>
    Data: this model represents the various types a data an app can request, the model stores the the sensitivity level and the name  *![](images/object.png) <br> Figure 3.7.1 Object Diagram* 
   ## 3.8 Implementation  
   ### 3.8.1 Database operations
The system uses the built in ORM for django, this allows for efficient database operations and ensures the compatibility of the functions and the database. 
### 3.8.2 Security
 CSRF protection is enabled on communication being the web application and the chrome browser extension to secure the secure transfer of data. 
# 4\. Problems and Resolution
##  4.1 Limitations in Assessing App privacy practices 
 One of the primary limitations of the project was the restricted scope we had to adhere to while assessing app privacy practices. As our data collection was confined to the main page we had limited information on the data practices of different apps and how they intended to use collected data.This limitation posed a real challenge to fully evaluating the practices of each app.<br><br>
  Since we didn't have a detailed view of how all apps intended to use the data we decided malpractice could be screened for by adopting a comparative approach. This approach was informed by an earlier prototype of the project where the weights of different data items were adjusted depending on the category as we recognized that different categories of apps had different requirements for what's considered functional as opposed to optional data. By comparing the apps with others in its category we respect the principle that there are different expectations for different apps while being able to highlight potentially risky privacy practices with limited information.
  ##  4.2 Technical Challenges in Data Presentation and platform compatibility  
  The main technical problem faced while making this project was determining how we were to effectively represent the data needed for the system to function and selecting a platform that would be most compatible with our design goals. As mentioned in our proposal this project started with a physical analysis of the behavior of apps in the app store and research into the consequences of different data types in crisis situations. We needed a platform that could connect our research information, the collected data and the user. We needed a solution that not only allowed the system to analyze the data and was also capable of visualizing the data in a user-friendly manner. <br><br>
   We explored various platforms and tools and ultimately concluded that Djanjo was best suitable for our backend framework. Django's model systems enable efficient data management in our system with the use of its many-to-many relationships. By allowing each data type to be linked to multiple apps it negates the need to manage complex data structures or multiple lists. The Object-Relational-Mapping provided in Django allowed the system to perform comparative analysis, a key aspect of our system. 
   # 5.Testing 
   ## 5.1 User Study Group 
This user study aimed to evaluate the usability, design preferences, and functional effectiveness of the Anaid Security tool, a data transparency platform designed to calculate and display privacy risk scores for iOS apps. The study sought to gather actionable feedback to refine the tool’s interface, address technical issues, and prioritize feature development based on user needs.  
### 5.1.1 Methodology 
30 participants aged 18–45 were recruited via Instagram advertisements and word-of-mouth referrals. The demographic breakdown of them is as follows:<br><br>
 56% (17) aged 18–24, 23% (7) aged 25–34, 13% (4) aged 35–44, and 7% (2) aged 45+.<br><br>
  With the technical proficiency of the participants being; 10 beginners, 15 intermediates, 5 advanced users.<br><br> 
  Before any of the testing commenced participants signed informed consent and participant information forms (available in the GitLab in “docs/User-Study-Group/Informed Consent” and “docs/User-Study-Group/Participant Information Form” respectively ).<br><br>
   Sessions averaged 40 minutes and included a brief introduction to Anaid Security’s purpose. <br><br>
   During the testing participants interacted with two UI mockups (A and B) presented in randomized order to mitigate bias. They later were asked on their preference in regards to the mockups show. (the mockups can be found in the Gitlab in “docs/User-Study-Group/Ui Design Mockups”) Additionally they were required to use the Web app to navigate through browsing apps, adding apps to their profile and accessing the “Further App Info” section. If there was still sufficient time, the participant would also test the Chrome extension to check app risk scores on the iOS App Store. <br><br>
   After completing the testing of the software participants completed a user feedback form ( found on GitLab in “docs/User-Study-Group/User Study Feedback” ), including likelihood scales, yes/no questions, and open-ended responses. 6 participants volunteered for follow-up interviews, providing deeper qualitative insights.  
### 5.1.2 Key Findings 
Our Key Findings from this study was Mockup A was preferred by 74% (22/30) of participants for its minimalist layout and color-coded risk scores. Mockup B (26%, 8/30) appealed to advanced users who valued detailed category comparisons but was criticized as “cluttered” and “overwhelming.” <br><br>
87% found the Chrome extension useful for real-time checks, but 4 participants reported technical issues (e.g., lag, incomplete results).<br><br>
 The “Further App Info” section was 73% praised for its transparency into data collection practices, but 30% requested simpler language. The relative risk score (later renamed “Risk Temperature”), 68% found it helpful for understanding app risks in context, but advanced users critiqued its lack of methodological transparency. <br><br>
 From the further interviews, we received more transparency critiques on our end. Where the participants argued how they could trust our application when we were open about how we calculate all of the risk information. Additionally participants suggested extra features like a leaderboard to show the worst and most risky apps, as well as a feature to display how the risk scores of an app changed overtime. Unfortunately the extra features were not able to be implemented in the current version of Anaid Security.  
### 5.1.3 Results
 Based on feedback, the following changes were prioritized due to the time constraints. Mockup A was fully integrated into the system for its broad appeal.We added color-coded pie charts to the "Further App Info" section, visually breaking down data types collected by apps for easier understanding. We also simplified some of the technical terms so it was better suited for everyday use  (e.g., replaced “relative risk score” with “Risk Temperature”). Furthermore we also included a “How it Works” section on our web app to enhance clarity of risk results.<br><br>
  Some features due to the time constraints could not be implemented and due to our method of participant recruitment  via Instagram may have skewed toward younger, tech-savvy demographics.<br><br>
   However overall the study validated Anaid Security’s core value proposition – empowering users to make informed decisions about app privacy. Participants overwhelmingly endorsed the tool’s utility, with 82% stating they would integrate it into their daily routines. The iterative feedback process successfully refined the UI, improved clarity, and highlighted critical areas for future development. 
## 5.2 Unit Testing
 Unit tests were conducted to ensure the reliability, accuracy, and stability of our code by verifying that individual components from our utils.py file function as expected. We wanted to catch potential issues early. Through our testing, we successfully managed to achieve this goal, as our tests provided consistent validation of functionality and helped to identify and resolve defects promptly.<br><br>
  All tests use unittest.mock to simulate HTTP requests, avoiding real network calls. This ensures that if the test fails it's not due to any external dependencies. Edge Cases like Malformed HTML, missing tags, large pages, and empty content were covered. We also ensured that we verified  correct values or None for invalid/missing data. There were a total of 15 tests that covered core parsing logic, error handling, edge cases. (to see the unit tests go to “code/anaidtest/anaid/tests.py” on GitLab) 
  ## 5.3 Integration Testing
   In addition to unit testing, we performed integration tests as well to validate the interaction between different components and ensure smooth end-to-end functionality.  These tests focused on verifying the correct processing of real-world data, making sure when the components were run together they were handling internal communications without any major errors. We conducted these integration tests in the “roughwork” branch in our Gitlab repository for the event that if components were incompatible it would not interfere with the main Anaid Security system. <br><br>
   As we progressed with unit testing, we found additional edge cases that were incorporated into both unit and integration tests to further assist our validation process. This included handling unexpected API response structures, timeouts, and varying content encodings. By implementing these additional tests, we improved the overall performance of our system. 
   # 6\. Installation Guide
   ## 6.1 Prerequisites
The installation guide assumes the tester has the following softwares installed: 
- Python version 3.8 or higher 
 - including requirements.txt 
- Node.js 
- Google Chrome 
- Optionally: Git 
# 6.2 Setup  
### 6.2.1 Setup of Django Environment 
1. The tester should clone the repository from GitLab, they can do this by running the following command.<br>
 ``` git clone [https://gitlab.computing.dcu.ie/willid26/2025-csc1049-deze-anaid-security.git](https://gitlab.computing.dcu.ie/willid26/2025-csc1049-deze-anaid-security.git) ``` <br>
 ```cd code ```<br>
 ```cd anaidtest ```
 2. Ensure the correct requirements package is installed.<br>
 ``` pip install \-r requirements.txt ``` 
 3. Set up the database by running migrations <br>
 ```python manage.py makemigrations```<br>
 ``` python manage.py migrate```
  4. Then you can finally run the django development server<br>
 ```python manage.py runserver```  
 5. To access the running server got to “[http://127.0.0.1:8000/](http://127.0.0.1:8000/) ” 
 <br><br>
 That is the Django Environment setup complete. 
### 6.2.2 Setup of Chrome Extension
1. In the chrome web browser, open the page “chrome://extensions/ ” 
2. Once on the chrome extensions website main page, enable developer mode by switching the toggle icon located on the top right corner of the screen 
3. Click the “Load unpacked”  button 
4. Select the “code/extensiontest” directory 
5. Verify that it's been loaded in correctly, by spotting a chrome extension named “App Store Scraper” 
<br><br>That is the Chrome Extension setup complete.  

# **7\. Supporting Information**

We have compiled a Bibliography of all our sources used through the development of Anaid Security; it can be found called bibliography.md in the top level of our Gitlab repository.  

