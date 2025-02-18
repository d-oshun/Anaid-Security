document.getElementById("scrapeButton").addEventListener("click", async () => {
  console.log("Scrape button clicked!");
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  console.log("Current tab:", tab);

  // Check if the tab URL is valid (e.g., an App Store page)
  if (!tab.url || !tab.url.includes("apps.apple.com")) {
    document.getElementById("status").textContent = "Error: Please navigate to an App Store page.";
    return;
  }

  // Inject a content script to scrape the page
  chrome.scripting.executeScript({
    target: { tabId: tab.id },
    function: scrapePage,
  }, (results) => {

    console.log("Scraping results:", results); 

    if (chrome.runtime.lastError) {
      document.getElementById("status").textContent = "Error: " + chrome.runtime.lastError.message;
      return;
    }

    const scrapedData = results[0].result;

    console.log("Scraped data:", scrapedData);

    if (scrapedData) {
      sendDataToWebApp(scrapedData);
    } else {
      console.log("No data found on page");
      document.getElementById("status").textContent = "No data found on this page.";
    }
  });
});

// Function to scrape the page
function scrapePage() {
  const appId = document.querySelector('meta[name="apple:content_id"]')?.content;
  const appName = document.querySelector('h1.product-header__title')?.textContent.trim();
  const appCategory = document.querySelector('.information-list__item__definition a.link')?.textContent.trim();

  const privacyCards = document.querySelector('.app-privacy__cards');
  const appData = [];
  if (privacyCards) {
    privacyCards.querySelectorAll('.privacy-type__grid-content').forEach(item => {
      if (!item.classList.contains('privacy-type__data-category-heading')) {
        appData.push(item.textContent.trim());
      }
    });
  }

  return { appId, appName, appCategory, appData };
}

// Function to send data to the web app
async function sendDataToWebApp(data) {
  try {
    const response = await fetch("http://localhost:8000/extension_handler/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
      keepalive: true, // Ensures the request continues even if the page is closed
    });
    if (response.ok) {
      console.log("Data sent successfully!");
    } else {
      const errorText = await response.text();
      console.log(`Failed to send data: ${errorText}`);
    }
  } catch (error) {
    console.log(`Error: ${error.message}`);
  }
}

chrome.runtime.onMessage.addListener((message) => {
  if (message.action === "displayResults") {
      const results = message.results;
      
      // Show results container
      document.getElementById('results').style.display = 'block';
      
      // Update content
      document.getElementById('appName').textContent = results.appName;
      document.getElementById('riskScore').textContent = results.riskScore;
      document.getElementById('relRiskScore').textContent = `${results.relRiskScore} stars`;
      
      // Display data list
      const dataList = document.getElementById('dataList');
      dataList.innerHTML = '';
      results.dataCollected.forEach(item => {
          const li = document.createElement('li');
          li.textContent = item;
          dataList.appendChild(li);
      });
  }
});
