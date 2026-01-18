const puppeteer = require('puppeteer');

(async () => {
  console.log("🚀 البراق انطلق... مختبر الوعي في الخدمة");
  try {
    const browser = await puppeteer.launch({
      executablePath: '/usr/bin/chromium-browser', // هاد السطر هو الساروت
      args: ['--no-sandbox', '--disable-setuid-sandbox']
    });
    const page = await browser.newPage();
    
    // هنا كنكتبو الخدمة اللي بغينا (مثلا كود الوعي أو استخراج البيانات)
    await page.goto('https://google.com'); 
    console.log("✅ المتصفح خدام بنجاح يا المهندس!");

    await browser.close();
  } catch (err) {
    console.error("❌ وقع مشكل: ", err);
  }
})();

