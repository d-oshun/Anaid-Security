chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === "sendDataToBackend") {
      const { appId, appName, appCategory, appData } = request.data;
  
      // Replace with your Django backend URL
      const backendUrl = "https://your-django-backend.com/web_scrape_handler/";
  
      // Send data to the backend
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
          console.log("Data sent to backend:", data);
        })
        .catch((error) => {
          console.error("Error sending data to backend:", error);
        });
    }
  });