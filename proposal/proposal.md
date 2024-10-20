**School of Computing**

CSC1049 Year 3 Project Proposal Form
 

_**SECTION A:**_

**Project Title:**  Anaid Security

**Student 1 Name:** Diana Williams Oshun -  **ID Number** 23101961 

**Student 2 Name:** Diana Eze -     **ID Number** 22418194 

**Staff Member Consulted:** Harshvardhan J. Pandit



**Mission Statement**

Identify (risk/privacy) information that can aid in decision making when installing apps for smartphones.

Ensure the privacy information provided is transparent and understandable.

Keep users informed and aware about privacy and security implications before they commit to an app.

**Description**

Our project focuses on increasing the visibility of data and privacy information to the customer of apps in order to keep them safe and informed. _[2]_

In order to facilitate this we are creating a system for identifying the data being collected, the type of data collected and how much risk it poses to the user, in the case of a data breach or otherwise.

We decided to focus on the app store so users can be informed before they commit to a download._[1]_

Our system is based on two parts, the privacy information collected and the underlying algorithm that determines the risk factor before clearly and neatly displaying the data to the user in a clear to understand fashion.


**Work Division**

The work will be assigned in an agile scrum environment. _[4]_ There will be weekly meetings to discuss the work done, issues and new tasks. Additionally there will be two 15 minute check in meetings organised in between the scrum sprints to ensure that the work is progressing smoothly.  We will also be holding weekly meetings with our supervisor for the duration of this project, with impromptu meetings as needed.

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

Languages to be used: python, bootstrap, javascript, react, html, css

First we will manually analyse 10 apps at random, we will record all the personal data items requested by the app. We will separate this data into three categories, functional data (data that is nessarcy for the app to funtion), optional data (non-essential relevant data), and invasive data (unnecessary and irrelevant data).
then we will calculate the ratio of the respective data types, apps that have a higher ratio of invasive data will have a lower rating on the privacy score. 
For the risk assessment, we will record how sensitive this data is to return a data risk score, each data item can be numbered from 1 - 3 One being non-special personal data , two being sensitive personal data and three being special category personal data.

We will also document the apps reasoning for requests the data and do our own research on the potential risk to the the end user in the event of a data breach, in this way we can create a dictionary that will map the data item to very short pieces of information aimed at educating and informing the end-user.

Apps in different categories have different requirements for the least amount of data they need to function and we will take this into account.

We will come up with clear and concise ways to explain the potential impacts on the end users highlighting important or overlooked aspects. The algorthim we desgin will be an automated version of our manual analysis process. 

We will be using python to scrape the website to retrieve the unique identification of the application the user is viewing, the tags/description of the app and the personal data it requests.

We will translate this data into a machine readable format using the DPV. _[8] [9]_

The algorithm will use the tags/description to discern the category of the app. We will start with streaming, gaming, social media, ecommerce, health, education, and utility.


The information will then be passed through two functions, one for privacy and one for risk; these functions will be an automated version of the manual methods mentioned above.



the first funtion will determine the invasiveness of the data. We will be using a point system to visualise the potential risk _[7]_. We will be rating the data on a scale of one to three to repesent the risk it can pose in the event of a third party having access to the data.
One being non-special personal data _[5]_, two being sensitive personal data _[6]_ and three being special category personal data _[5]_
we will keep track of the total number of points and have defined boundaries 

Based on this information the user will receive a risk assessment score for the application so they will be able to quickly understand how much of a risk they are taking by authorising access to certain data.

The the second functionn will highlight the general relevance of the data. the ratio of functional, optional, and invasive data will be calculated to be returned to the user. 

The final output will be text highlighting areas of concerns, this to us means the request of sensitive personal data and irrelevant data. The name of the data item will map to a prewritten description. Names and descriptions will be displayed to the end user in bullet points. 

Users will also be able to add this app to a collection of other apps in their profile on the website, they will always have constant and immediate access to the privacy risk information.


Below is a flowchart to better visualise the process.

```mermaid
graph TD
    A[Request Analysis] --> B[Scrape Website]
    B --> |Retrieve App information| C{Was the data retrieved?}
    C --> D[Yes] --> F[Format Data]
    C --> E[No] --> G[Error] --> H[End]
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

**Design**



We will have a simple and clear design, we will focus on the principles of prioritising and visual hierarchy.

Our goal with this project is to aid users with understanding the privacy information clearly and concisely so it's important that the design of our systems reflects that. _[3]_ We will follow visual and the design guidelines proven to increase reading speed,information retention and make sure that the web site and applications are visually accessible inline with or above the industry standards.

We will work to avoid using heavy legal or technical jargon, the information displayed to the end-user will be written in layman’s terms. Will also incorporate visual aids/icons/images in our design to aid in the users understanding.

The assessment can be shown to the user through the web extension or the website.
We will display the information using a traffic light colour coding system for the extensions background, the end user will see the colour which corresponds to our rating for the application.


**Validation**

We will test the system thoroughly at different stages.
First we will make a web app as a prototype of the chrome extension, the purpose of this web app is to have a base to test the functions capabilities.

We will create a web scraper and test its functionality through simple displays on the web app.

Next we will use this app to test our algorithm. In order to determine the risk factor we will develop an algorithm that will take into account the above specifications. We will test this using static inputs before integration. When we are satisfied with the outputs we will feed it information from the web scraper.

The web app will continue to feature in this project as we intend to use it to help users organise their different groups of privacy information by storing them altogether on the profile. We will test this using sample models of apps to make sure the saving function is working as intended before adding an interface through the web scraper to allow users to add the app they are viewing on the page to their profile.

**References**

_[1] Apple, “App Privacy Details - App Store,” Apple Developer. https://developer.apple.com/app-store/app-privacy-details/_
‌

_[2] P. G. Kelley, L. F. Cranor, and N. Sadeh, “Privacy as part of the app decision-making process,” Proceedings of the SIGCHI Conference on Human Factors in Computing Systems - CHI ’13, 2013, doi: https://doi.org/10.1145/2470654.2466466._

_[3] S. Zhang and N. Sadeh, “Do Privacy Labels Answer Users’ Privacy Questions?,” Workshop on Usable Security and Privacy, Feb. 2023, https://par.nsf.gov/biblio/10426770_

_[4] “Agile Project Management with Scrum,” Google Books, 2024. https://books.google.com/books?hl=en&lr=&id=6pZCAwAAQBAJ&oi=fnd&pg=PT7&dq=scrum+agile&ots=kdqWRXcvgR&sig=Q_RI0L55HpQ_d4qH-PzJqfOiqI4_
‌

_[5] GDPR Art.4-1 Art. 9, European Union, “General data protection regulation (GDPR),” General Data Protection Regulation (GDPR), 2018. https://gdpr-info.eu/_

_[6] European Commission, “What personal data is considered sensitive?,” commission.europa.eu. https://commission.europa.eu/law/law-topic/data-protection/reform/rules-business-and-organisations/legal-grounds-processing-data/sensitive-data/what-personal-data-considered-sensitive_en_
‌

_[7] Y. Xiao et al., “Lalaine: Measuring and Characterizing Non-Compliance of Apple Privacy Labels at Scale,” Jun. 2022, doi: https://doi.org/10.48550/arxiv.2206.06274._

_[8] “Data Privacy Vocabulary (DPV),” Github.io, Aug. 2024. https://w3c.github.io/dpv/2.0/dpv/#vocab-personal-data_
‌

_[9] “Data Privacy Vocabulary (DPV),” Github.io, Aug. 2024. https://w3c.github.io/dpv/2.0/dpv/#vocab-risk_

‌ 
‌