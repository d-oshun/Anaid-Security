


# **CSC1049**

# **Anaid Security**

## **[Diana Williams Oshun](mailto:diana.williams26@mail.dcu.ie), 23101961**  
## **[Diana Eze](mailto:diana.eze2@mail.dcu.ie), 22418194**

### **Software Requirements Specification**

### **Document**

**Version: 1**	**Date: 11/29/2024**

## **Table of Contents**

**[*1\.  Introduction*](#heading=)**

[***1.1  Purpose***](#heading=)

[***1.2  Scope***](#heading=)

[***1.3  Definitions, Acronyms, and Abbreviations.***](#heading=)

[***1.4  References***](#heading=)

[***1.5  Overview***](#heading=)

[**1.6 Preliminary Schedule**](#1.6-preliminary-schedule)

[***2\.  The Overall Description***](#heading=)

[***2.1  Product Perspective***](#heading=)

[***2.1.1 System Interfaces***](#heading=)

[***2.1.2 Interface Mockups***](#heading=)

[***2.1.2.1 Risk Score***](#2.1.2.1-risk-score)

[***2.1.2.2 Website Homepage***](#2.1.2.2-website-homepage)

[***2.1.2.3 Sign up Page***](#2.1.2.3-sign-up-page)

[***2.1.2.4 Login Page***](#2.1.2.4-login-page)

[***2.1.3 Hardware Interfaces***](#heading=)

[***2.1.4 Software Interfaces***](#heading=)

[***2.1.5 Communications Interfaces***](#heading=)

[***2.1.6 Memory Constraints***](#heading=)

[***2.1.7  Concept of Operations***](#heading=)

[**2.1.7.1 Sub State Diagram**](#2.1.7.1-sub-state-diagram)

[**2.1.7.2 Chrome Extension State Machine**](#2.1.7.2-chrome-extension-state-machine)

[***2.1.8 Site Adaptation Requirements***](#heading=)

[***2.2  Product Functions***](#heading=)

[***2.3  User Characteristics and Objectives***](#heading=)

[***2.4  Operational Scenarios***](#2.4-operational-scenarios)

[**2.5  Flowchart**](#2.5-flowchart)

[***2.6  Communication Diagrams***](#heading=)

[**2.7  Sequence Diagrams**](#2.7-sequence-diagrams)

[**2.8  Constraints**](#2.8-constraints)

[***2.9 Assumptions and Dependencies***](#heading=)

[***2.10 Apportioning of Requirements.***](#heading=)

[***3\.  Specific Requirements***](#heading=)

[***3.1 Use Case Diagrams***](#heading=)

[***3.1.1 Figures For Use Case Diagrams***](#heading=)

[***3.2 Software System Attributes***](#heading=)

[***3.2.1 Reliability***](#heading=)

[***3.2.2 Availability***](#heading=)

[***3.2.3 Security***](#heading=)

[***3.2.4 Maintainability***](#heading=)

[***3.2.5 Portability***](#heading=)

[***4\. System Architecture***](#heading=)

[***4.1\. Deployment Diagrams***](#heading=)

[***5\. Supporting Information***](#heading=)


# **1\.  Introduction**


## **1.1  Purpose**  

The purpose of this document is to go over the software specifications and clearly outline the necessary requirements needed to develop the tool Anaid Security.  We will analyse the system functionality, user characteristic, system architecture and other requirements needed to ensure the system performs as intended. This SRS document will provide information primarily for software developers, but also may be of interest to stakeholders of the system.

## **1.2  Scope** 

The tool to be produced is Anaid Security. It is a tool to provide transparency for privacy and security information associated with applications. The system’s aim is to inform users about the dangers and implications to their data that's being collected by apps, assisting them to make better-informed decisions before installing said app.  Throughout this document we will mention the selection of probable features to be included in future releases of the tool. [30]

## **1.3  Definitions, Acronyms, and Abbreviations.**  

| *ACRONYM OR TERM* | *DEFINITION* |
| :---- | :---- |
| *SRS* | Software Requirements Specification [15] |
| *Functional Data* | Data necessary for an app to operate as intended |
| *Optional Data* | Data that enhances functionality but is not mandatory |
| *Invasive Data* | Data irrelevant to the app’s core purpose, potentially risky if collected |
| *Privacy Ratio* | Ratio of functional, optional, and invasive data in an app’s collection practices |
| *Risk Score* | A numerical indicator of the potential risks based on the sensitivity of the data collected |
| *DPV* | Data Privacy Vocabulary \- a machine readable format for structuring privacy-related data [16] |
| *GDPR* | General Data Protection Regulation [17] |
| *API* | Application Programming Interface [18] |

## **1.4  References** 

*[1]“Block Diagram - Learn about Block Diagrams, See Examples,” Smartdraw.com, 2022. https://www.smartdraw.com/block-diagram/?srsltid=AfmBOoo8sFbtpUITWJMpyAcE3uF2vlmbJzoXmTRTu0UTJl_5yviusnQI*

*[2]Teamgantt, “What is a Gantt Chart? Gantt Definitions & Uses | TeamGantt,” Teamgantt, 2024. https://www.teamgantt.com/what-is-a-gantt-chart*

*[3]Mermaid Layouts, “Mermaid Layouts,” The GitLab Handbook, Aug. 02, 2023. https://handbook.gitlab.com/handbook/tools-and-tips/mermaid/*

*[4]V. Friedman, “10 Principles Of Good Website Design — Smashing Magazine,” Smashing Magazine, Oct. 01, 2021. https://www.smashingmagazine.com/2008/01/10-principles-of-effective-web-design/* 

*[5]Lucidchart, “What Is a Flowchart,” Lucidchart.com, 2019. https://www.lucidchart.com/pages/what-is-a-flowchart-tutorial* 

*[6]Visual Paradigm, “What is State Machine Diagram?,” Visual-paradigm.com, 2019. https://www.visual-paradigm.com/guide/uml-unified-modeling-language/what-is-state-machine-diagram/*

*[7]Visual Paradigm, “All You Need to Know about State Diagrams,” www.visual-paradigm.com. https://www.visual-paradigm.com/guide/uml-unified-modeling-language/about-state-diagrams/*

*[8]American Society for Quality, “What is a flowchart? Process flow diagrams & maps,” ASQ.org, 2019. https://asq.org/quality-resources/flowchart*

*[9]Visual Paradigm, “What is Communication Diagram?,” www.visual-paradigm.com. https://www.visual-paradigm.com/guide/uml-unified-modeling-language/what-is-communication-diagram/* 

*[10]GeeksforGeeks, “Communication Diagram Unified Modeling Language(UML),” GeeksforGeeks, Sep. 04, 2024. https://www.geeksforgeeks.org/communication-diagram-unified-modeling-languageuml/*

*[11]GeeksforGeeks, “Unified Modeling Language (UML) | Sequence Diagrams,” GeeksforGeeks, Oct. 27, 2017. https://www.geeksforgeeks.org/unified-modeling-language-uml-sequence-diagrams/*

*[12]GeeksforGeeks, “Use Case Diagram,” GeeksforGeeks, Nov. 24, 2023. https://www.geeksforgeeks.org/use-case-diagram/* 

*[13]“Use case Diagram syntax and features,” PlantUML.com. https://plantuml.com/use-case-diagram*

*[14]Lucidchart, “What is a Data Flow Diagram,” Lucidchart.com, 2017. https://www.lucidchart.com/pages/data-flow-diagram*

*[15]L. Rosencrance, “Software Requirements Specification (SRS),” SearchSoftwareQuality, Sep. 2019. https://www.techtarget.com/searchsoftwarequality/definition/software-requirements-specification*

*[16]“Guides for Data Privacy Vocabulary (DPV),” Github.io, 2024. https://w3c.github.io/dpv/guides/*

*[17]Department of Enterprise, Trade and Employment, “Data Protection and the General Data Protection Regulation (GDPR),” enterprise.gov.ie. https://enterprise.gov.ie/en/who-we-are/corporate-information/data-protection/*

*[18]“What is an API? (Application Programming Interface) | MuleSoft,” MuleSoft, 2024. https://www.mulesoft.com/api/what-is-an-api* 

*[19] GDPR Art.4-1 Art. 9, European Union, “General data protection regulation (GDPR),” General Data Protection Regulation (GDPR), 2018. https://gdpr-info.eu/*

*[20] European Commission, “What personal data is considered sensitive?,” commission.europa.eu. https://commission.europa.eu/law/law-topic/data-protection/reform/rules-business-and-organisations/legal-grounds-processing-data/sensitive-data/what-personal-data-considered-sensitive_en*
‌
*[21] Y. Xiao et al., “Lalaine: Measuring and Characterizing Non-Compliance of Apple Privacy Labels at Scale,” Jun. 2022, doi: https://doi.org/10.48550/arxiv.2206.06274*

*[22]OWASP, “Password Storage · OWASP Cheat Sheet Series,” cheatsheetseries.owasp.org, 2021. https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html*

*[23]L. Richardson, “Beautiful Soup Documentation — Beautiful Soup 4.4.0 documentation,” Crummy.com, 2019. https://www.crummy.com/software/BeautifulSoup/bs4/doc/*

*[24]Django, “Django documentation | Django documentation,” Django Project, 2024. https://docs.djangoproject.com/en/5.1/*

*[25]SQLite, “SQLite Documentation,” Sqlite.org, 2019. https://www.sqlite.org/docs.html*

*[26]E. Stevens, “7 fundamental UX design principles all designers should know - UX Design Institute,” UX Design Institute, Jun. 22, 2022. https://www.uxdesigninstitute.com/blog/ux-design-principles/*

*[27]“Extensions,” Chrome for Developers. https://developer.chrome.com/docs/extensions*

*[28]S. Chapagain, “How to Create Your Own Google Chrome Extension,” freeCodeCamp.org, Feb. 03, 2022. https://www.freecodecamp.org/news/building-chrome-extension/*

*[29]“What Is Scraping | About Price & Web Scraping Tools | Imperva,” Learning Center. https://www.imperva.com/learn/application-security/web-scraping-attack/*

*[30]H. J. Pandit et al., “Creating a Vocabulary for Data Privacy,” Lecture Notes in Computer Science, pp. 714–730, Oct. 2019, doi: https://doi.org/10.1007/978-3-030-33246-4_44.*


## **1.5  Overview**  

Anaid Security is a privacy and security assessment tool designed to enhance user awareness about the risks involved with downloading apps. The system will assess apps by analysing their data collection practices and categorising the data into functional, optional, or invasive types. The tool will provide a privacy and security score and present this information to the user in an easy to understand format i.e using traffic light coloured coded system.

Anaid Security will integrate a Chrome browser extension for real time app assessment and then a web platform for managing app collections and detailed insights. Both of these systems work together to enhance user access to apP privacy information, ensuring accessibility and transparency.


## **1.6 Preliminary Schedule [2][3]** <a name ="#1.6-preliminary-schedule"></a>

The preliminary schedule for Anaid Security outlines the key tasks, dependencies and deliverables required for the system to be developed on schedule. The project begins with **Proposal Submission** on October 1, 2024, and proceeds through a structured timeline with key deliverables, including the **SRS Document** (due November 29, 2024\) and the final **Submission of Project** on December 20, 2024\. 

The development process involves parallel and sequential activities to ensure efficiency. For example, while the **Ethics Form** is completed in the first two weeks of November, the team simultaneously begins **Learning** [28] to familiarize themselves with required tools and frameworks. The **Development Process** starts on November 13, 2024, following the Ethics Form's completion, and runs for 70 days to ensure a robust and functional system is built.

Testing phases are scheduled to follow development in stages. **Unit Testing** begins on November 26, 2024, ensuring individual components work as intended, followed by **Integration Testing** and **User Group Testing** in January 2025\. These phases validate system cohesion and user satisfaction, ensuring the project is ready for submission and subsequent demonstration in February 2025\.

This plan ensures all tasks are interdependent and aligned with project goals, supporting a seamless workflow from conception to delivery.

```mermaid
gantt
    title Anaid Security Timeline
    dateFormat  YYYY-MM-DD
    axisFormat  %d-%m-%Y
    tickInterval 7d  %% This sets a 1-week interval for more divisions
    excludes weekends  %% Exclude weekends for clearer segmentation

    section Deadlines
    Proposal Submission                 :a1, 2024-10-01, 17d
    Proposal Presentation               :after a1, 10d
    SRS Document                        :a2, 2024-11-01, 29d
    Submission of Project               :a3, 2024-12-20, 48d
    Project Demonstration               :a4, 2025-02-24, 4d  

    section Tasks
    Ethics Form                         :b1, 2024-11-01, 12d
    Learning                            :b13, 2024-11-07, 54d
    Development Process                 :b11, 2024-11-13, 70d
    Integration Testing                 :b3, after b2, 10d 
    Unit Testing                        :b2, 2024-11-26, 40d
    User Group Testing                  :after b3, 13d

```
*Figure 1.6.1 Anaid Security preliminary Timeline*  

# **2\.  The Overall Description**


## **2.1  Product Perspective**  

Anaid Security is an independent tool, however it interacts with various external systems such as app stores. The main functionality is centred around extracting and analysing data and permission for apps from the App Store and providing privacy and risk assessment scores to the user through a chrome extension and website.[27]

While there are existing privacy tools, Anaid focuses solely on app data collection practices and their alignment with user privacy. This targeted approach differentiates it from broader cybersecurity products.

![BlockDiagram](https://drive.google.com/file/d/11TGUIZGIcf556AfR3BpwOZw-UJSejh1P/view?usp=drive_link)  
Figure 2.1 Block Diagram [1]

### **2.1.1 System Interfaces**

The system interacts with external systems. 

For online app stores it retrieves the metadata like permission, developer-provided app description and privacy policies. 

It also has to interact with the Chrome web browser, as this is where the extension is hosted that integrates real time privacy scores while users browser app pages.

### 

### **2.1.2 Interface Mockups [4]**

### **2.1.2.1 Risk Score** <a name ="#2.1.2.1-risk-score"></a>

Anaid Security will display this type of notification as seen in Figure 2.1.2.1 to the user after the Chrome extension has analysed the application the user wished to download. It will display either a red, orange or green icon to indicate to the user the level of risk to the user if such an application was downloaded. It will also display some information that it gathered during the analysis. The user will additionally have the option to read a more in dept analysis of the application if they wish by pressing the  more info button.

*![RiskMessageMockup](https://drive.google.com/file/d/1f8SxtYMTbf1hKGKXuX3woKJW1alnyOsj/view?usp=drive_link)*  
*Figure 2.1.2.1 Risk pop up for medium risk*

### **2.1.2.2 Website Homepage** <a name ="#2.1.2.2-website-homepage"></a>

When the user goes to our website they will be shown a page that looks similar to Figure 2.1.2.2 . The user will be able to access their account profile,  the sign up page, login page as well as info about our tool.

*![HomepageMockup](https://drive.google.com/file/d/1kzMyAS5TnkRJCI7WrKG1l-lxrOaZWpQn/view?usp=drive_link)*  
*Figure 2.1.2.2 Home Page*


### **2.1.2.3 Sign up Page** <a name ="#2.1.2.3-sign-up-page"></a>

When the sign up button is pressed the user is brought to the sign in page like seen in Figure 2.1.2.3. Here the user is expected to create a new account. They can do so by entering their full name, email and password. Additionally the user also has the option to sign up with their Google or Facebook account. In the event that the user already has an account they can click the blue highlighted login word at the bottom of the page and they will be brought to the login page instead.

*![SignUpPageMockup](https://drive.google.com/file/d/1sNXBsTN7yoERe32Ay2G-qZvPmK8iraXs/view?usp=drive_link)*

*Figure 2.1.2.3 Sign up page*

### **2.1.2.4 Login Page** <a name ="#2.1.2.4-login-page"></a>

Upon pressing the login button on the home page the user is brought to a screen that looks similar to Figure 2.1.2.4. The user is required to enter in their login details to access their account, which is an email and password.  They also have the option to sign up to a new account if they don't actually have an account already, they can do this by pressing the blue highlighted signup here at the bottom of the page.

*![LoginPageMockup](https://drive.google.com/file/d/1KKIauCo8Bd7DMK4bgE9REeOQKvjp9LTl/view?usp=drive_link)*  
*Figure 2.1.2.4 Login Page*

### 

### **2.1.3 Hardware Interfaces**

This is the systems minimal hardware requirements:

- Chrome Web Browser installed on users' devices.  
- No dedicated hardware devices are required.


### **2.1.4 Software Interfaces**

Anaid Security relies on external softwares:

- Django (Python) version 4.x : used for hosting the website. [24][25] 
- Chrome Web Extension API: allows for extension functionalities.  [27]
   

### **2.1.5 Communications Interfaces**

The system will use the following communication protocols:

- HTTPS: which is to secure the communication between web platforms and app store pages.  
- REST APIs: this is for standard data exchange for the Chrome Extension components.

### **2.1.6 Memory Constraints**

The tool is designed to operate on devices with the minimum constraints of:

- Minimum RAM requirement: 4 GB

### **2.1.7  Concept of Operations**

### **2.1.7.1 Sub State Diagram [6][7]** <a name ="#2.1.7.1-sub-state-diagram"></a>

The authentication process is given by the Sub-State Diagram seen in Figure 2.1.7.1. It starts in the idle state, where the user has the option to log in to an existing account or create a new one. In the Sign-Up flow, the user enters their account information at the Input Sign-Up Details sub-state. The system checks their credentials in the Verify sub-state after submission. The user completes the registration and returns to the Idle state for login if the credentials are valid, moving them to the Sign-Up Success state. If the details they entered aren’t correct it moves to the Error sub-state, and the user is asked to input their information again.

After the user is brought to the Login flow where they proceed to enter their credentials in the Input Login Details sub-state. The system checks their information in the Verify sub-state after submission. The user enters the Login Success state, gains access to the system, and advances to the following stage if the credentials are legitimate. If they enter incorrect information they're brought to the Error sub-state and are subsequently asked to re enter their credentials. 
 
*![subStateDiagram](https://drive.google.com/file/d/117lZHIbJg_iU9Ngm8GLGrHFDQ66qj8Ve/view?usp=drive_link)*  
*Figure 2.1.7.1 Sub State Diagram for the Login and Sign Up*

### **2.1.7.2 Chrome Extension State Machine [6][7]** <a name ="#2.1.7.2-chrome-extension-state-machine"></a>

The use of the Chrome extension is given by the Sub-State Diagram seen in Figure 2.1.7.2. The procedure starts at the idle state, where the user has a variety of options.

The system gathers and assesses the required data in the Perform Risk Analysis state when the user chooses to examine an app for privacy and data risks. They then go to the View Risk Report state, which displays a thorough risk assessment.  After being pleased, users can log off of the system or go back to the idle state to carry out further tasks. When a user logs out, the system enters the Exit state, which closes the session safely.

*![stateMachineDiagram](https://drive.google.com/file/d/1zre_u5M5vt_KqW7mNsTBwK4l2-FwnYY1/view?usp=drive_link)*  
*Figure 2.1.7.2 State Machine diagram for using the Extension*

### **2.1.8 Site Adaptation Requirements**

There is minimal set up required for site adaptation:

- Users must have the Chrome Extension installed and link it to their Anaid Security account [22]

No additional hardware, network or environmental modifications are necessary for the usage of Anaid Security.

## **2.2  Product Functions** 

The Anaid Security system has a number of primary functions to ensure the privacy and risk scores are properly output to the user.

- Data Collection: It is necessary to collect data from App stores in relation to the apps we are analysing. We need the app description, permissions,  developer information ect. We get this info by web scraping the page, and by collecting this data periodically we can ensure that it's up to date and relevant. [29] 
- Assessment Algorithm: An appropriate algorithm will be employed to evaluate the risk and privacy levels of apps based factors like permissions requested, developer credibility and user reviews. It will categorise the pps into risk levels and generate a small report.  
- Notification via Chrome Extension: The extension will have a notification function where it outputs the results of the algorithm to the user, to notify them of the risk scores and dangers with downloading the app.  
- Website Interactions: The website will be interactive, the user will be able to add and remove risk scored apps that they saved to their profile. As well as be able to compare the risk scores of same category apps to better choose which one to download.

## **2.3  User Characteristics and Objectives** 

The intended users of Anaid Security exhibit the following characteristics. They would have a moderate education level with a familiarity with the common app store interfaces. As well as a basic level of security practices, whether that be changing their password regularly, never saving their login details, using disposable credit cards or other practices. Generally they will be security conscious. Their experience level can vary from casual user to tech savvy individuals. Similarly their technical expertise would be limited. This results in the intuit interfaces and straightforward notifications. The user characteristics necessitate both simple, accessible interfaces for casual users.

In regards to the User Objectives, users aim to be able to quickly identify risks related to future applications they may download so that they can proactively address future vulnerabilities. For non technical users, they would prioritise an intuitive interface with clear instructions and straightforward outputs. The transparency of the results with detailed, easy to understand explanations of the risk levels and recommended advice is desired by users. 

## **2.4  Operational Scenarios** <a name ="#2.4-operational-scenarios"></a>

**Scenario 1: Chrome Extension**

User Dino visits an app store to download a popular social media app.

She opens the Chrome extension, which instantly displays a privacy score of "Red," indicating high risk.

The extension explains that the app requests unnecessary access to sensitive personal data.

Dino decides not to install the app based on this information.

**Scenario 2: Website**

User Madi uses the Anaid Security website to compare privacy risks for several fitness tracking apps

She logs into her profile and views a saved list of apps, each with privacy and risk scores. She then compares the privacy and risk scores for all the fitness tracking apps.

Madi selects an app with a "Green" privacy score and limited invasive data.

## **2.5  Flowchart [3][5][8]** <a name ="#2.5-flowchart"></a>

```mermaid
graph TD
    A[Request Analysis] --> B[Scrape Website]
    B --> |Retrieve App information| C{Was the data retrieved?}
    C --> D[Yes] --> F[Format Data]
    C --> E[No] -->B
    F --> |Collect Data Type, Sensitivity, Relevance| I[Categorize the App]
    I --> J[Analyze Data for Risk Score]
    J --> K[Determine Risk Score]
    J --> L[Save Critical Information]
    L --> AF[Retrieve Description]
    AF --> X
    K --> X[Format Summary of Assessment]
    X --> AA[Show Summary to the User]
    AA --> O
 
    
    O{Add App to Profile?} --> P[Yes]
    O --> Q[No]
    P --> AE[App is added to Profile]
    AE --> AB[End]
    Q --> AB

    I --> T[Analyze Data for Privacy Ratio]
    T --> L
    T --> U[Determine Privacy Ratio]
    U --> X
```
*Figure 2.5.1 Flowchart*   

## 

## 

## **2.6  Communication Diagrams [9][10]** 

![SignUpCommunicationDiagram](https://drive.google.com/file/d/14B04JO1_Uzw-WyDt9MVSATcNpx2Vchj1/view?usp=drive_link)  
Figure 2.6.1 Sign up Communications

![LoginCommunicationDiagram](https://drive.google.com/file/d/17_MCsSOKmFE3448hOv80QDL_Xs7RH1k5/view?usp=drive_link)  
Figure 2.6.2 Login Communications

![RiskAnalysisCommunicationDiagram](https://drive.google.com/file/d/1IuJ4mOZYk0Miaf2H7tKO7jv8SWZEFS1e/view?usp=drive_link)  
Figure 2.6.3 Risk Analysis Communications

![SaveAppCommunicationDiagram](https://drive.google.com/file/d/1WOy7J7LzHKJv1hEU55LcnSHgwX4vU5Sk/view?usp=drive_link)  
Figure 2.6.4 Save App to Profile Communications

## **2.7  Sequence Diagrams [11]**  <a name ="#2.7-sequence-diagrams"></a>

*![SignUpSequenceDiagram](https://drive.google.com/file/d/1nHnSqqEj5wXp6PDK_LoyyXQ-oC3szyVc/view?usp=drive_link)*  
*Figure 2.7.1 Sign Up Sequence*

*![LoginSequenceDiagram](https://drive.google.com/file/d/1qeQc3E6W-tpaO-FQ6DjqHgSboa1NjPfa/view?usp=drive_link)*  
*Figure 2.7.2 Login Sequence*

*![RiskAnalysisSequenceDiagram](https://drive.google.com/file/d/1y4QE3PK_e1uPAEdfipkW8B5Sem8M-g-r/view?usp=drive_link)*

*Figure 2.7.3 Risk Analysis Sequence*

*![SaveAppSequenceDiagram](https://drive.google.com/file/d/1aaz4dN8B0XC53laxN_GMRNkwC08_mS1L/view?usp=drive_link)*

*Figure 2.7.4 Save App to Profile Sequence*

## **2.8  Constraints**  <a name ="#2.8-constraints"></a>

For the Anaid Security system there are some constraints that need to be taken into consideration when developing the system. There are regulatory policies like the GDPR for data collections dn user data protection that we must comply with. Especially when adhering to the app store terms of service for web scraping. In respect to Hardware limitations, Anaid Security is designed for devices with at least 4BG RAM for optimal performance. Additionally, it also requires compatibility with Chrome Extensions.

The criticality of the Anaid Security must be up to par, with system failures not exceeding 0.5% on monthly operations. Furthermore we must ensure that the connectivity between the extension and the website are smooth with secure transmissions.

## **2.9 Assumptions and Dependencies**

Anaid Security has a number of assumptions and dependencies:

- **Assumptions:** this would be that App store platforms will not block or significantly restrict the systems web scraping method. Additionally users will have internet connectivity to access the platform and extension  
- **Dependencies:** The system relies on consistent data formats as well as the availability of third-party libraries for the risk analysis algorithms.


## **2.10 Apportioning of Requirements.**

For our initial version of Anaid security we will be implementing a Chrome extension with basic risk notifications, a website with app search and save options for app’s risk scores and will have an automated risk assessment algorithm.

In future versions we plan to include advanced filtering and comparative analysis tools, multi-language support for international users and integration with additional app stores and corporate dashboards.

# **3\.  Specific Requirements**  

## **3.1 Use Case Diagrams [12][13]**

*![UseCaseDiagram](https://drive.google.com/file/d/1cEShrOXCzsejkfak31b0X7-wCZw2btuE/view?usp=drive_link)*  
*Figure 3.1 Use Case Diagram*  
*(See supporting information \[a\] for plant uml code)*

### **3.1.1 Figures For Use Case Diagrams**

**Use Case \#1**

| USE CASE 1 (UC-001) | Create Account |  |
| :---- | :---- | :---- |
| **Goal in Context** | New users to the site do not have an account and will need one in order to use the site |  |
| **Scope & Level** | Website, primary |  |
| **Preconditions** | New user does not have an account and can not sign in |  |
| **Success End Condition** | New user logged in, now having access to the ability to save app analysis with new account |  |
| **Failed End Condition** | New user account issue detected, return error message back to user |  |
| **Primary, Secondary Actors** | Primary: User |  |
| **Trigger** | New user selects "sign up" on login screen when prompted |  |
| **DESCRIPTION** | **Step** | **Action** |
|  | 1 | New user lands on landing page |
|  | 2 | New user selects "sign up" button |
| **EXTENSIONS** | **Step** | **Branching Action** |
|  | 1a | User already has an account and would like to set up a new one |
| **VARIATIONS** |  | **Branching Action** |
|  | 1a | None |

**Use Case \#2**

| USE CASE 2 (UC-002) | Log in |  |
| :---- | :---- | :---- |
| **Goal in Context** | User logs in to their account to check the apps they have saved to their profile on the website when they are initially greeted with the login page when they enter the website |  |
| **Scope & Level** | Website, primary |  |
| **Preconditions** | User has a pre-existing account |  |
| **Success End Condition** | User logged in, now having access to the ability to check previously saved risk analysis |  |
| **Failed End Condition** | Log in unsuccessful due to misinput of email or password or system error |  |
| **Primary, Secondary Actors** | Primary: User |  |
| **Trigger** | user selects "log in" on home screen when prompted |  |
| **DESCRIPTION** | **Step** | **Action** |
|  | 1 | User gets to landing page |
|  | 2 | User greeted with login page |
|  | 3 | User logs in with valid credentials |
|  | 4 | User brought to homepage |
| **EXTENSIONS** | **Step** | **Branching Action** |
|  | 4a | User can not log in due to not having an account in 3\. Prompt user to sign up page. (UC-001) |
|  | 4b | User can not log in due to incorrect credentials in 3\. Prompt user back to login page |
| **VARIATIONS** |  | **Branching Action** |
|  |  | None |

**Use Case \#3**

| USE CASE 3 (UC-003) | Log out |  |
| :---- | :---- | :---- |
| **Goal in Context** | User that is currently logged in to website  account wants to log out of their account |  |
| **Scope & Level** | Website, primary |  |
| **Preconditions** | User is currently signed in with their account |  |
| **Success End Condition** | User is logged out and brought back to log in page |  |
| **Failed End Condition** | User cannot log out, display error message to user |  |
| **Primary, Secondary Actors** | Primary: User |  |
| **Trigger** | User selects "logout" button on personal home screen when logged in |  |
| **DESCRIPTION** | **Step** | **Action** |
|  | 1 | User logged in on home screen |
|  | 2 | User presses "logout" button presented |
| **EXTENSIONS** | **Step** | **Branching Action** |
|  | 1a | None |
| **VARIATIONS** |  | **Branching Action** |
|  | 1a | None |

**Use Case \#4**

| USE CASE 4 (UC-004) | Risk Assessment Request |  |
| :---- | :---- | :---- |
| **Goal in Context** | The user requests a privacy and risk assessment for an application they are interested in |  |
| **Scope & Level** | Website/Extension, primary |  |
| **Preconditions** | User is logged into their account The user has identified an app to analyse |  |
| **Success End Condition** | The Risk assessment results for the selected app are displayed to the user |  |
| **Failed End Condition** | The risk assessment fails due to incomplete data, app not being available, or a system error |  |
| **Primary, Secondary Actors** | Primary: User Secondary: App Store |  |
| **Trigger** | User clicks on “Request Risk Assessment” for an app |  |
| **DESCRIPTION** | **Step** | **Action** |
|  | 1 | User selected an app for assessment |
|  | 2 | System retrieved the app data from the App Store |
|  | 3 | System processes data using the algorithm, |
|  | 4 | Results are output to the user |
| **EXTENSIONS** | **Step** | **Branching Action** |
|  | 2a | App data is unavailable, displays an error |
|  | 3a | System error during processing, retry |
| **VARIATIONS** |  | **Branching Action** |
|  | 1a | User retries with a different app for analysis |

**Use Case \#5**

| USE CASE 5 (UC-004) | View Risk Assessment Results |  |
| :---- | :---- | :---- |
| **Goal in Context** | The user views the results of the completed risk assessment for an application |  |
| **Scope & Level** | Website/Extension, primary |  |
| **Preconditions** | User is logged in and has requested an app risk assessment(UC-004) |  |
| **Success End Condition** | Risk assessment results are displayed in a readable format |  |
| **Failed End Condition** | Results cannot be displayed due to missing data or a system error |  |
| **Primary, Secondary Actors** | Primary: User |  |
| **Trigger** | User selects “View Results” after requesting the risk assessment |  |
| **DESCRIPTION** | **Step** | **Action** |
|  | 1 | User navigates to “View Results” |
|  | 2 | System retrieved the risk assessment information |
|  | 3 | Results are displayed with the relevant details |
| **EXTENSIONS** | **Step** | **Branching Action** |
|  | 2a | System error, display a message to try again later |
| **VARIATIONS** |  | **Branching Action** |
|  | 3a | Results include additional context |

**Use Case \#6**

| USE CASE 6 (UC-004) | Save App to Profile |  |
| :---- | :---- | :---- |
| **Goal in Context** | The user save the app and its risk assessment results to their profile for future reference |  |
| **Scope & Level** | Website, primary |  |
| **Preconditions** | User is logged in and has completed a risk assessment for the app |  |
| **Success End Condition** | App is saved to the user's profile |  |
| **Failed End Condition** | App is not saved due to a system error |  |
| **Primary, Secondary Actors** | Primary: User |  |
| **Trigger** | User Click on “Save to Profile” |  |
| **DESCRIPTION** | **Step** | **Action** |
|  | 1 | User selects “Save to Profile” |
|  | 2 | System saves app and assessment |
|  | 3 | Confirmation message is displayed |
| **EXTENSIONS** | **Step** | **Branching Action** |
|  | 2a | System error, it displayed the error message |
| **VARIATIONS** |  | **Branching Action** |
|  | 2b | User re-attempts saving after error |

**Use Case \#7**

| USE CASE 7 (UC-004) | View Saved Apps |  |
| :---- | :---- | :---- |
| **Goal in Context** | The user views the list of previously saved a\[ps and their risk assessment details |  |
| **Scope & Level** | Website, primary |  |
| **Preconditions** | User is logged in and has saved at least one app |  |
| **Success End Condition** | Saved apps and their details are displayed |  |
| **Failed End Condition** | No saved apps are found or data retrieval fails |  |
| **Primary, Secondary Actors** | Primary: User |  |
| **Trigger** | User clicks on “Saved Apps” in their profile |  |
| **DESCRIPTION** | **Step** | **Action** |
|  | 1 | User navigates to their profile |
|  | 2 | System retrieves list of saved apps |
|  | 3 | Saved apps and details are displayed |
| **EXTENSIONS** | **Step** | **Branching Action** |
|  | 2a | No apps found, displays “No saved apps” |
|  | 2b | System error, tells the user to try again later |
| **VARIATIONS** |  | **Branching Action** |
|  | 3a | User can delete or update saved app entries |

## **3.2 Software System Attributes**

### **3.2.1 Reliability**

| NFR | Anaid Security must ensure a dependable and consistent performance to avoid service interruptions and maintain trust in its ability to reliably relay risk and privacy assessments to the user. |
| :---- | :---- |
| Rationale | Reliability is crucial for the tool to ensure users can rely on its results when making informed decisions. Any failure in the system could lead to misinformed vulnerabilities or delays in identifying privacy and security risks. |
| Satisfaction Criteria | The system must be operational and error-free during 99.9% of its usage time, and critical processes, such as real-time risk analysis, must execute without failure. |
| Measurement | Reliability will be evaluated through stress testing under different conditions. Error and failure logs will be reviewed quarterly to ensure compliance with the 99.9% operational uptime. Automated redundancy checks will ensure failover mechanisms are functional. |

# 

### **3.2.2 Availability**

| NFR | Anaid Security must maintain high availability to ensure continuous analysis of users' potential apps they may download. |
| :---- | :---- |
| Rationale | Downtime in a system centered around transparency for privacy and risk concerns can leave users uninformed and download risky apps. High availability is crucial to maintain user trust and system reliability. |
| Satisfaction Criteria | The system must achieve an uptime of 99.9%, allowing for no more than 8.76 hours of downtime annually. |
| Measurement | System logs will record all instances of downtime. Uptime reports will be reviewed monthly to ensure the 99.9% target is met. Automated monitoring tools will be implemented to detect and resolve outages promptly. |

# 

### **3.2.3 Security**

| NFR | Anaid Security must safeguard user data and system functionality against unauthorized access, breaches, and other cyber threats. |
| :---- | :---- |
| Rationale | As a security awareness platform, Anaid Security must lead by example in ensuring its system remains secure and impervious to attacks. This includes protecting sensitive user data and preventing unauthorized system alterations. |
| Satisfaction Criteria | The system must implement robust encryption for data in transit and at rest. User authentication will include multi-factor authentication. All security events, such as unauthorized access attempts, must be logged and flagged for review. |
| Measurement | Security will be validated through regular penetration testing and vulnerability assessments. |

### 

### **3.2.4 Maintainability**

| NFR | Anaid Security shall support regular updates and maintenance to ensure long-term reliability, adaptability and alignment with emerging cybersecurity standards. |
| :---- | :---- |
| Rationale | To remain effective  Anaid Security must be easy to maintain and update. Regular updates will address vulnerabilities, improve performance, and incorporate user feedback. |
| Satisfaction Criteria | Updates and patches must be communicated to users 2-5 days in advance. Maintenance requiring downtime should not exceed 24 hours, and downtime notifications must be issued in advance. |
| Measurement | Maintainability will be ensured through: Consistent coding standards. Automated testing to verify updates before deployment. Regular team reviews of code and architecture to enhance future maintainability. |

# 

### **3.2.5 Portability**

| NFR | Anaid Security must be accessible across multiple devices that can run the Chrome web browser. |
| :---- | :---- |
| Rationale | Accessibility across platforms increases user reach and usability. Although initial deployment focuses on web browsers, future developments will expand to include mobile compatibility. |
| Satisfaction Criteria | The system must perform consistently on the Chrome web browser and adapt seamlessly to different screen sizes and resolutions. |
| Measurement | Testing will be conducted on devices with varying operating systems and resolutions to ensure functionality. Compatibility will be validated through browser testing tools and user feedback sessions. |

# **4. System Architecture** 

Python library BeautifulSoup will be used to scrape the app store for the necessary information. [23]
Django will be used as the framework for the website.[24]  
DBSqlLite will be used as the database for storing the analysed apps and their respective data.[25]
A web API will be used to facilite communicsation between the chrome extension and the webapp for requsting information from the Chrome extension and sending the information back to the Chrome extension.



The algorithm will use the tags/description to discern the category of the app. We will start with streaming, gaming, social media, ecommerce, health, education, and utility.

The information will then be passed through two functions, one for privacy and one for risk; these functions will be an automated version of the manual methods mentioned above.

The first function will determine the invasiveness of the data. We will be using a point system to visualise the potential risk \[21\]. We will be rating the data on a scale of one to three to represent the risk it can pose in the event of a third party having access to the data.  
One being non-special personal data \[19\], two being sensitive personal data \[20\] and three being special category personal data \[19\]  
we will keep track of the total number of points and have defined boundaries 

Based on this information the user will receive a risk assessment score for the application so they will be able to quickly understand how much of a risk they are taking by authorising access to certain data.

The second function will highlight the general relevance of the data. the ratio of functional, optional, and invasive data will be calculated to be returned to the user. 

The final output will be text highlighting areas of concerns, this to us means the request of sensitive personal data and irrelevant data. The name of the data item will map to a prewritten description. Names and descriptions will be displayed to the end user in bullet points. 

Users will also be able to add this app to a collection of other apps in their profile on the website, they will always have constant and immediate access to the privacy risk information.

The user will have three options for accessing this privacy and risk assessment information, the first being via the Chrome extension while the user is browsing the app store alternatively the user can enter the url to the page on the appstore into the web app and have the the assessment be analysed there and finally the user can view previously assessed apps that they have saved to their account. 

## **4.1 Deployment Diagrams** 

*![Scenario1](https://drive.google.com/file/d/1Zte5xFZQkrvtP9p2I1F5CU9ahAzFahqG/view?usp=drive_link)*  
*Figure 4.1 Scenario 1 deployment diagram*

*![Scenario2](https://drive.google.com/file/d/1b_HUUZkRg4ej7PvoRD8CkJ-m92YC3Rz0/view?usp=drive_link)*  
*Figure 4.2  Scenario 2  Deployment diagram.*

*![DataFlowDiagram](https://drive.google.com/file/d/1RiqwpyDiesM9pEIsi4NB4i5W7O36pN8r/view?usp=drive_link)*  
*Figure 4.3 Data Flow Diagram [14]*

# **5. Supporting Information**

*\[a\] plant uml code for the Use Case diagram*  
*@startuml*  
*left to right direction*  
*skinparam packageStyle rectangle*

*actor User*  
*actor AppStore*

*package "Anaid Security System" {*  
    *usecase "Sign Up" as UC1*  
    *usecase "Log In" as UC2*  
    *usecase "Request Risk Assessment" as UC3*  
    *usecase "Receive Assessment Results" as UC4*  
    *usecase "Save App to Profile" as UC5*  
    *usecase "View Saved Apps" as UC6*  
*}*

*User \--\> UC1*  
*User \--\> UC2*  
*User \--\> UC3*  
*User \--\> UC4*  
*User \--\> UC5*  
*User \--\> UC6*

*UC3 \--\> AppStore : "Scrape App Data"*

*@enduml*

*\[b\] Plant UML code for the Deployment Diagram *Scenrio 1*

*@startuml*
*!define DATABASE <&database>*
*!define SERVER <&server>*

*actor "User" as User*

*node "Browser" {*
    *[Chrome Extension]*
    *node "App Store Website" {*
        *[App Store]*
    *}*
*}*

*node "Web Application" {*
    *[Django Framework]*
    *database "SQLite" as Database*
    *[Web API]*
*}*

*User --> [App Store] : Browse apps*
*[Chrome Extension] --> [App Store] : Scrapes app data*
*[Chrome Extension] --> [Web API] : Sends scraped data*

[*Web API] --> [Django Framework] : Processes data*
*[Django Framework] --> Database : Store analysis results*
*Database --> [Django Framework] : Retrieve stored data (if needed)*

*[Django Framework] --> [Web API] : Return assessment results*
*[Web API] --> [Chrome Extension] : Sends analysis results*
*[Chrome Extension] --> User : Display assessment results*
*@enduml*


*\[c\] Plant UML code for the Deployment Diagram *Scenrio 2*

*@startuml*
*!define DATABASE <&database>*
*!define SERVER <&server>*

*actor "User" as User*

*node "Web Browser" {*
    *[Web Application Frontend]*
*}*
*node "Web Application Backend" {*
    *[Django Framework]*
    *database "SQLite" as Database*
    *[Scraper (BeautifulSoup)]*
}

*node "App Store Website" {*
    *[App Store]*
*}*

*User --> [Web Application Frontend] : Enter URL*
*[Web Application Frontend] --> [Django Framework] : Submit URL*
*[Django Framework] --> [Scraper (BeautifulSoup)] : Scrape data from URL*
*[Scraper (BeautifulSoup)] --> [App Store] : Request app details
*
*[Scraper (BeautifulSoup)] --> [Django Framework] : Return scraped data*
*[Django Framework] --> Database : Store analysis results*
*Database --> [Django Framework] : Retrieve stored data (if needed)*

*[Django Framework] --> [Web Application Frontend] : Display assessment results*
*[Web Application Frontend] --> User : Show analysis and risk score*
*@enduml*


