//const csrf_token = "HOhy5F96yVj5dAzmISe0tf98a2ixHNvR";
var currentAppId; 

// Function to fetch the CSRF token
document.getElementById("scrapeButton").addEventListener("click", async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  // Check if the URL is an App Store URL
  if (!tab.url || !tab.url.includes("apps.apple.com")) {
      document.getElementById("status").textContent = "Error: Please navigate to an App Store page.";
      return;
  }
  // collecting the data
  chrome.scripting.executeScript({
      target: { tabId: tab.id },
      function: scrapePage,
  }, (results) => {
      const scrapedData = results[0].result;
      // Sending the scraped data to the background script
      if (scrapedData) {
          chrome.runtime.sendMessage({
              action: "sendDataToBackend",
              data: scrapedData
          });
      }
  });
});

// Function to scrape the appstore page
function scrapePage() {

  // fecthing the variables
  const appId = document.querySelector('meta[name="apple:content_id"]')?.content;
  currentAppId = appId;
  const appName = document.querySelector('h1.product-header__title')?.textContent.trim();
  const appCategory = document.querySelector('.information-list__item__definition a.link')?.textContent.trim();
  const appData = [];
  const privacyCards = document.querySelector('.app-privacy__cards');
  console.log(privacyCards);

  if (privacyCards) {
    const privacyItems = privacyCards.querySelectorAll('.privacy-type__grid-content')
    privacyItems.forEach(item => {
    if (!item.classList.contains('privacy-type__grid-content privacy-type__data-category-heading')) {
        appData.push(item.textContent.trim());
        }
      });
  }else {
    console.error('privacyCards element not found');
  }
  // Returning the scraped data
  return { appId, appName, appCategory, appData };
}


// Function to display the results
chrome.runtime.onMessage.addListener((message) => {
  console.log("Received message:", message.results);
  if (message.action === "displayResults") {
      const results = message.results;
      console.log("Displaying results:", results);
      
      const resultsContainer = document.getElementById('results');

      // make resultsContainer visible
      if (resultsContainer) {
          resultsContainer.style.display = 'block';
      }
      const furtherInfoContainer = document.getElementById('furtherInfoContainer');
      if (furtherInfoContainer) {
          furtherInfoContainer.style.display = 'block';
      }
    ``
      // make futherInfoContainer button visible
      const furtherInfoButton = document.getElementById('furtherInfoButton');
      if (furtherInfoButton) {
          furtherInfoButton.style.display = 'block';
          furtherInfoButton.addEventListener('click', () => {
              const c_app_id = parseInt(results.appId, 10);
              const appUrl = `http://localhost:8000/browse/`;
              chrome.tabs.create({ url: appUrl });
          });
      }

      // Update the displayed data
      const nameElement = document.getElementById('appName');
      const riskElement = document.getElementById('riskScore'); 
      const relRiskElement = document.getElementById('relRiskScore');
      const dataList = document.getElementById('dataList');

      if (nameElement) nameElement.textContent = results.appName || 'N/A';
      if (riskElement) riskElement.textContent = results.riskScore.toString()|| 'N/A';
      if (relRiskElement) relRiskElement.textContent = results.relRiskScore.toString() || 'N/A';
      
      if (dataList && results.appData) {
          dataList.innerHTML = '';
          results.appData.forEach(item => {
              const li = document.createElement('li');
              li.textContent = item;
              dataList.appendChild(li);
          });
      }

  }

});

// handle the login button
document.getElementById("login-button").addEventListener("click", async () => {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;
  const statusElement = document.getElementById("login-status");

  // Input validation feedback
  if (!email || !password) {
      statusElement.textContent = "Please fill in all fields";
      statusElement.className = "status-message warning";
      return;
  }
  try{
    // Check if the user is already logged in
    const csrfToken = await getCsrfToken(); 
    

    const response = await fetch("http://localhost:8000/login/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": csrfToken,
      },
      body: JSON.stringify({
        email: email,
        password: password,
      }),
      credentials: 'include',
    });
    const data = await response.json();
    // Check if the login was successful
    if (response.ok) {
    
      statusElement.textContent = "Login successful!";
      statusElement.className = "status-message success";
      document.getElementById("login-status").textContent = "Login successful!";
      document.getElementById("login-section").style.display = "clear";
      
      
    }
  } catch (error) {
    console.error("Error:", error);
    statusElement.textContent = "Login failed. Please try again.";
    statusElement.className = "status-message error";
  }}
);


function getCsrfToken() {
  return new Promise((resolve, reject) => {
    // Fetch the CSRF token cookie
    chrome.cookies.get(
      { url: "https://localhost:8000/get-csrf-token", name: "csrftoken" },
      (cookie) => {
        if (chrome.runtime.lastError) {
          // error handling
          console.error("Error fetching CSRF token:", chrome.runtime.lastError);

          reject(chrome.runtime.lastError);

        } else if (cookie) {

          // CSRF token found
          console.log("CSRF token found:", cookie.value);
          resolve(cookie.value);
        } 
        
      }
    );
  });
}


// function getCurrentAppId() {
//   const app_id = document.querySelector('meta[name="apple:content_id"]')?.content;
//   return JSON.parse(app_id);
// }
      

async function addToProfile() {
  // getting the CSRF token
    const csrfToken = getCsrfToken();

    const curr_app_id = currentAppId;
    if (!curr_app_id) {
      alert("App ID is missing or invalid. Please check the meta tag.");
      return;
    }
    const encodedAppId = encodeURIComponent(curr_app_id);

    fetch(`http://localhost:8000/add_app/${encodedAppId}`, {
        method: 'POST',
        headers: {
            'X-CSRFToken': csrfToken,
            'Content-Type': 'application/json',
        },
        credentials: 'same-origin'
    })
    .then(response => {
        if (!response.ok) {
            return response.json().then(err => { throw err; });
        }
        return response.json();
    })
    .then(data => alert(data.message))
    .catch(error => alert(error.message || 'An error occurred'));
}

document.addEventListener('DOMContentLoaded', () => {
  const addToProfileButton = document.getElementById('addToProfileButton');
  if (addToProfileButton) {
      addToProfileButton.addEventListener('click', () => {
          addToProfile(currentAppId);
          console.log("App ID:", currentAppId ,"added to profile");
      });
  }
});

async function verifyAuthState(){
  try {
      const result = await chrome.storage.local.get('token');
      return {
          isAuthenticated: !!result.token,
          token: result.token
      };
  } catch (error) {
      return {
          isAuthenticated: false,
          token: null
      };
  }
}


function notifyUser(message) {
  const statusElement = document.getElementById('status');
  if (!statusElement) {
      const statusDiv = document.createElement('div');
      statusDiv.id = 'status';
      statusDiv.className = 'status-message';
      document.body.appendChild(statusDiv);
  }
  
  statusElement.textContent = message;
  statusElement.style.display = 'block';
  
  // hide after 3 seconds
  setTimeout(() => {
      statusElement.style.display = 'none';
  }, 3000);
}
