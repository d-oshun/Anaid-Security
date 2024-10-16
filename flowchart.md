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