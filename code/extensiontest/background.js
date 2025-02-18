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
          app_id: appId,
          app_name: appName,
          app_category: appCategory,
          app_data: appData,
        }),
      })
        .then((response) => response.json())
        .then((data) => {
          console.log("Response from backend:", data);
          chrome.tabs.sendMessage(sender.tab.id, {
            action: "backendResponse",
            data: data
          });
        })       
        .catch((error) => {
          console.error("Error sending data to backend:", error);
        });
    }
  });