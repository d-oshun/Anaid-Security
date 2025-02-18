chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === "sendDataToBackend") {
    const { appId, appName, appCategory, appData } = request.data;

    const backendUrl = "http://localhost:8000/extension_handler/";

    fetch(backendUrl, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        appId: appId,
        appName: appName,
        appCategory: appCategory,
        appData: appData,
      }),
    })
    .then((response) => response.json())
    .then((data) => {
        console.log("Response received:", data);
        chrome.runtime.sendMessage({
            action: "displayResults",
            results: {
                appName: data.app_name,
                appData: data.app_data,
                riskScore: data.risk_score,
                relRiskScore: data.rel_risk_score,
            }
        });
    })
    .catch((error) => {
        console.error("Error:", error);
    });
  }
});
