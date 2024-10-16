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