**School of Computing**

CSC1049 Year 3 Project Proposal Form
 

_**SECTION A:**_

**Project Title:**  Anaid Security

Student 1 Name: Diana Williams Oshun -  ID Number 23101961 

Student 2 Name: Diana Eze -     ID Number 22418194 

Staff Member Consulted: Harshvardhan J. Pandit



**Mission Statement**

Identify (risk/privacy) information that can aid in decision making when installing apps for smartphones.

Ensure the privacy information provided is transparent and understandable.

Keep users informed and aware about privacy and security implications before they commit to an app.

**Description**

Our project focuses on increasing the visibility of data and privacy information to the customer of apps in order to keep them safe and informed. _[3]_

In order to facilitate this we are creating a system for identifying the data being collected, the type of data collected and how much risk it poses to the user, in the case of a data breach or otherwise.

We decided to focus on the app store so users can be informed before they commit to a download.

Our system is based on two parts, the privacy information collected and the underlying algorithm that determines the risk factor before clearly and neatly displaying the data to the user in a clear to understand fashion.


**Work Division**

The work will be assigned in an agile scrum environment. There will be weekly meetings to discuss the work done, issues and new tasks. Additionally there will be two 15 minute check in meetings organised in between the scrum sprints to ensure that the work is progressing smoothly.  We will also be holding weekly meetings with our supervisor for the duration of this project, with impromptu meetings as needed.

We have prepared a timeline for this project to be completed, as seen below.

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
    Submission of Project               :a3, 2024-12-20, 62d
    Project Demonstration               :a4, 2025-02-24, 4d  

    section Tasks
    Ethics Form                         :b1, 2024-11-01, 12d
    Development of Website              :b2, 2024-12-20, 7d
    Unit Test                           :after b2, 2d
    Development of Webscraper           :b3, 2024-12-29, 5d
    Unit Test                           :after b3, 3d
    Translating Data with the DPV       :b4, 2025-01-06, 4d
    Unit Test                           :after b4, 2d
    Creating Algorithm                  :b5, 2025-01-12, 10d 
    Unit Test                           :after b5, 4d
    Frontend                            :b6, 2025-01-26, 2d
    Unit Test                           :after b6, 2d
    User Login Interface                :b7, 2025-01-30, 3d
    Unit Test                           :after b7, 2d
    Develop the Application Model       :b8, 2025-02-04, 5d 
    Unit Test                           :after b8, 3d
    Create Chrome Extension             :b9, 2025-02-12, 4d
    Unit Test                           :after b9, 2d
    Integrate All Components            :b10, 2025-02-16, 3d 
    User Testing                        :after b10, 2d
```


**Implementation**

Before we start building our project we will analyse a small sample of apps from different categories to identify what pieces of personal data are necessary for certain applications to function and what data is unnecessary or can pose significant risk to the end user in the event of a third party having access to this data.

Apps in different categories have different requirements for the least amount of data they need to function and we will take this into account in our rating system.
We will come up with clear and concise ways to explain the potential impacts on the end users highlighting important or overlooked aspects.

We will use our observations to help design our algorithm. 


First we will be using python to scrape the website to retrieve the unique identification of the application the user is viewing.

Then we will also collect the information on the type of data the application requires the user to give access to inorder to download the application. This includes how much data, how sensitive the data is and how relevant the data is to the application. _[1] [2]_

We will translate this data into a machine readable format using the DPV.

Then we will analyse this data to determine the risk factor._[5]_

We will be using a point system to visualise the potential risk/privacy invasion.

We will be rating the data on a scale of one to three.

One being non-special personal data [6], two being sensitive personal data[
What personal data is considered sensitive? - European Commission]and three being special category personal data[GDPR Art.9] 
For each category any piece of personal data that is deemed as not relevant or unnecessary for the app to request but must be consented to in order to download the app will have one more point added to it.
we will keep track of the total number of points and have defined boundaries 


Based on this information the user will receive a risk assessment result for the application so they will be able to quickly understand how safe the application is for their privacy.


Users will be able to add this app to a collection of other apps in their profile on the website, they will always have constant and immediate access to the privacy information.

Below is a flowchart to better visualise the process.

```mermaid
graph TD
    A[Start] --> B[Scrape Website]
    B --> |Retrieve App ID| C{Was the data retrieved?}
    C --> D[Yes] --> F[Collect App Data]
    C --> E[No] -->G[Error] -->H[End]
    F--> |Collect Data Type, Sensitivity, Relevance|I[Translate Data to DPV Format]
    I --> J[Analyze Data for Risk Factor]
    J --> K{Determine Risk Factor}
    K --> L[High]
    K --> M[Low]
    L --> N[Show User Risk Assessment Result]
    M --> N
    N --> O{Add App to Profile}
    O --> P[Yes]
    O --> Q[No]
    P --> R[Save to Profile]
    Q --> S[End]
    R --> S

```

**Risk Assessment**

Conduct a Data Privacy Risk Assessment

“personal customer information such as names, addresses, and credit card details should be classified as highly sensitive” _[6]_

The following personal data is considered ‘sensitive’ and is subject to specific processing conditions:
personal data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs;
trade-union membership;
genetic data, biometric data processed solely to identify a human being;
health-related data;
data concerning a person’s sex life or sexual orientation. _[7] [8]_


We will be using a point system to visualise the potential risk/privacy invasion.
We are concerned with how sensitive the data is and how relevant the data is to the apps function.
Apps in different categories have different requirements for the least amount of data they need to function.
The information on the apps category can be found through web scraping as it is displayed on the app store page.

We will be rating the data on a scale of one to three.
One being personal data, two being sensitive personal data and three being special category personal data
For each category any piece of personal data that is deemed as not relevant or unnecessary for app to request but must be consented to in order to download the app will have one more pinot added to it.




**Design**

Languages to be used: python, bootstrap, javascript, react.

We will have a simple and clear design, we will focus on the principles of prioritising and visual hierarchy.

Our goal with this project is to aid users with understanding the privacy information clearly and concisely so it's important that the design of our systems reflects that. _[4]_ We will follow visual and the design guidelines proven to increase reading speed,information retention and make sure that the web site and applications are visually accessible inline with or above the industry standards.
The risk assessment can be shown to the user through the web extension or the website.
We will display the rating using a traffic light colour coding system for the extensions background, the end user will only see one colour which corresponds to our privacy rating for the application.
Underneath that will be a short overview of the data story of the app
If the collection of special category personal data is present, that will be displayed first with a short description of how that can affect the user.
Following that will be any data that is necessary for the app to collect but deemed irrelevant by our algorithm as well as its impacts also.
Lastly there will be a space for other data items we might want to highlight.



**Validation**

We will test the system thoroughly at different stages.
First we will make a web app as a prototype of the chrome extension, the purpose of this web app is to have a base to test the functions capabilities.

We will create a web scraper and test its functionality through simple displays on the web app.

Next we will use this app to test our algorithm. In order to determine the risk factor we will develop an algorithm that will take into account the above specifications. We will test this using static inputs before integration. When we are satisfied with the outputs we will feed it information from the web scraper.

The web app will continue to feature in this project as we intend to use it to help users organise their different groups of privacy information by storing them altogether on the profile. We will test this using sample models of apps to make sure the saving function is working as intended before adding an interface through the web scraper to allow users to add the app they are viewing on the page to their profile.

**References**

_[1] Apple, “App Privacy Details - App Store,” Apple Developer. https://developer.apple.com/app-store/app-privacy-details/_

_[2] “Provide information for Google Play’s Data safety section - Play Console Help,” support.google.com. https://support.google.com/googleplay/android-developer/answer/10787469?hl=en_
‌

_[3] P. G. Kelley, L. F. Cranor, and N. Sadeh, “Privacy as part of the app decision-making process,” Proceedings of the SIGCHI Conference on Human Factors in Computing Systems - CHI ’13, 2013, doi: https://doi.org/10.1145/2470654.2466466._

_[4] S. Zhang and N. Sadeh, “Do Privacy Labels Answer Users’ Privacy Questions?,” Workshop on Usable Security and Privacy, Feb. 2023, https://par.nsf.gov/biblio/10426770_

[6] GDPR Art.4-1
‌