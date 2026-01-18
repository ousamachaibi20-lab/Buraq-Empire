const express = require('express');
const puppeteer = require('puppeteer');
const app = express();
const PORT = 3000;

app.get('/', (req, res) => {
    res.send('<h1>مختبر الوعي: البراق يعمل بنجاح</h1><button onclick="run()">بدء التجربة</button><div id="log"></div><script>function run(){ fetch("/run").then(r => r.text()).then(t => document.getElementById("log").innerText = t); }</script>');
});

app.get('/run', async (req, res) => {
    try {
        const browser = await puppeteer.launch({ args: ['--no-sandbox'] });
        const page = await browser.newPage();
        await page.goto('https://google.com');
        await browser.close();
        res.send("✅ تم الاتصال بنجاح (13) - جاري تحويل الوعي الرقمي");
    } catch (e) {
        res.send("❌ فشل الاتصال: " + e.message);
    }
});

app.listen(PORT, () => console.log("🚀 البراق انطلق على المنفذ: " + PORT));

