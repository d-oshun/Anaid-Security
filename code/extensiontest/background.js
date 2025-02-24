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
        if ( data.app_id === null ) {
          throw new Error("App ID missing in backend response");
      }
        chrome.runtime.sendMessage({
            action: "displayResults",
            results: {
                appId: data.app_id,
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

async function sendDataToWebApp(data) {
  try {
    const { token } = await chrome.storage.local.get("token");

    const response = await fetch("http://localhost:8000/extension_handler/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${token}`, // Include the JWT
      },
      body: JSON.stringify(data),
    });

    if (response.ok) {
      const responseData = await response.json();
      console.log("Data sent successfully:", responseData);
      document.getElementById("status").textContent = "Data sent successfully!";
    } else {
      const errorText = await response.text();
      console.error(`Failed to send data: ${errorText}`);
      document.getElementById("status").textContent = `Error: ${errorText}`;
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    document.getElementById("status").textContent = `Error: ${error.message}`;
  }
}

  