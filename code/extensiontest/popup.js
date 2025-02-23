//const csrf_token = "HOhy5F96yVj5dAzmISe0tf98a2ixHNvR";

document.getElementById("scrapeButton").addEventListener("click", async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  if (!tab.url || !tab.url.includes("apps.apple.com")) {
      document.getElementById("status").textContent = "Error: Please navigate to an App Store page.";
      return;
  }

  chrome.scripting.executeScript({
      target: { tabId: tab.id },
      function: scrapePage,
  }, (results) => {
      const scrapedData = results[0].result;
      if (scrapedData) {
          chrome.runtime.sendMessage({
              action: "sendDataToBackend",
              data: scrapedData
          });
      }
  });
});

function scrapePage() {
  const appId = document.querySelector('meta[name="apple:content_id"]')?.content;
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
  console.log(appData);
  return { appId, appName, appCategory, appData };
}

chrome.runtime.onMessage.addListener((message) => {
  console.log("Received message:", message.results);
  if (message.action === "displayResults") {
      const results = message.results;
      // if (!results || !results.id) {
      //     console.error("Invalid results data:", results);
      //     alert("Failed to retrieve app details");
      //     return;
      // }
      console.log("Displaying results:", results);
      
      const resultsContainer = document.getElementById('results');
      if (resultsContainer) {
          resultsContainer.style.display = 'block';
      }
      const furtherInfoContainer = document.getElementById('furtherInfoContainer');
      if (furtherInfoContainer) {
          furtherInfoContainer.style.display = 'block';
      }

      const furtherInfoButton = document.getElementById('furtherInfoButton');
      if (furtherInfoButton) {
          furtherInfoButton.style.display = 'block';
          furtherInfoButton.addEventListener('click', () => {
          //   if (!results.id) {
          //     alert('App ID not found');
          //     return;
          // }
          const appId = Number(results.id);
          const appUrl = `http://localhost:8000/browse/${appId}`; // Use ID directly
          chrome.tabs.create({ url: appUrl });
              // const appId = parseInt(results.id);
              // const appUrl = `http://localhost:8000/browse/${appId}`;
              // chrome.tabs.create({ url: appUrl });
          });
      }
      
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
try {
  const csrfToken = await getCsrfToken();
  console.log("CSRF Token:", csrfToken);
  const response = await fetch("http://localhost:8000/login/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-CSRFToken": csrfToken,
    },
    body: JSON.stringify({ email, password }),
  });

  if (response.ok) {
    const data = await response.json();
    const token = data.token; // Assuming the backend returns a JWT
    chrome.storage.local.set({ token }, () => {
      statusElement.textContent = "Login successful!";
      statusElement.className = "status-message success";
      document.getElementById("login-status").textContent = "Login successful!";
      document.getElementById("login-section").style.display = "none";
      document.getElementById("scrape-section").style.display = "block";
    });
  } else {
    const error = await response.text();
    statusElement.textContent = "Invalid email or password";
    statusElement.className = "status-message error";
  }
} catch (error) {
  statusElement.textContent = "Network error - please check your connection";
  statusElement.className = "status-message error";
}
});

// function getCsrfToken(){
//   return new Promise((resolve, reject) => {
//     chrome.cookies.get({ url: "https://localhost:8000/get-csrf-token/", name: "csrftoken" }, (cookie) => {
//       if (cookie) {
//         resolve(cookie.value);
//         console.log("CSRF token found:", cookie.value);
//       } else {
//         console.log("CSRF token not found.");
//         chrome.cookies.getAll({domain: "localhost"}, (cookies) => {
//           console.log("All cookies:", cookies);
//         });
//       }
//     });
//   });}


function getCsrfToken() {
  return new Promise((resolve, reject) => {
    // Fetch the CSRF token cookie
    chrome.cookies.get(
      { url: "https://localhost:8000/get-csrf-token", name: "csrftoken" },
      (cookie) => {
        if (chrome.runtime.lastError) {
          // Handle Chrome API errors
          console.error("Error fetching CSRF token:", chrome.runtime.lastError);
          reject(chrome.runtime.lastError);
        } else if (cookie) {
          // CSRF token found
          console.log("CSRF token found:", cookie.value);
          resolve(cookie.value);
        } else {
          // CSRF token not found
          console.log("CSRF token not found. Listing all cookies for debugging:");

          // Fetch all cookies for the domain to debug
          chrome.cookies.getAll({ domain: "localhost" }, (cookies) => {
            console.log("All cookies for localhost:", cookies);

            // Reject with a meaningful error message
            reject(new Error("CSRF token not found. Please ensure you are logged in and the cookie is set."));
          });
        }
      }
    );
  });
}

      

function addToProfile(appId) {
    fetch(`/add_app/${appId}/`, {  // Ensure this matches the URL pattern
        method: 'POST',
        headers: {
            'X-CSRFToken': '{{ csrf_token }}',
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
          const appId = results.app_id;
          addToProfile(appId);
      });
  }
});

async function verifyAuthState() {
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
async function addToProfile(appId) {
  const authState = await verifyAuthState();
    
  if (!authState.isAuthenticated) {
      notifyUser("Please log in to add apps to your profile");
      document.getElementById("login-section").style.display = "block";
      document.getElementById("scrape-section").style.display = "none";
      return;
  }
  fetch(`/add_app/${appId}/`, {
      method: 'POST',
      headers: {
          'Content-Type': 'application/json',
      },
      credentials: 'same-origin'
  })
  .then(response => response.json())
  .then(data => notifyUser(data.message))
  .catch(error => notifyUser('An error occurred'));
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
  
  // Auto-hide after 3 seconds
  setTimeout(() => {
      statusElement.style.display = 'none';
  }, 3000);
}
