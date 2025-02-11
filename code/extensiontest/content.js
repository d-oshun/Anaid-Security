// Function to extract app information
function scrapeAppInfo() {
    const appIdMeta = document.querySelector('meta[name="apple:content_id"]');
    const appId = appIdMeta ? appIdMeta.content : null;
  
    const appNameMeta = document.querySelector('meta[name="apple:title"]');
    const appName = appNameMeta ? appNameMeta.content : null;
  
    const appCategoryTag = document.querySelector('dd.information-list__item__definition a.link');
    const appCategory = appCategoryTag ? appCategoryTag.textContent.trim() : "Unknown Category";
  
    const appData = [];
    const dataElements = document.querySelectorAll('span.privacy-type__grid-content.privacy-type__data-category-heading');
    dataElements.forEach((element) => {
      appData.push(element.textContent.trim());
    });
  
    return {
      appId,
      appName,
      appCategory,
      appData
    };
  }
  
  // Send scraped data to the background script
  const appInfo = scrapeAppInfo();
  chrome.runtime.sendMessage({ action: "sendDataToBackend", data: appInfo });