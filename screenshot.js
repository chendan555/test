const http = require('http');
const fs = require('fs');

// Simple approach: fetch the HTML content
const options = {
  hostname: '127.0.0.1',
  port: 8689,
  path: '/#/DataCenterN',
  method: 'GET'
};

const req = http.request(options, (res) => {
  let data = '';
  res.on('data', (chunk) => { data += chunk; });
  res.on('end', () => {
    console.log('Page content length:', data.length);
    console.log('First 500 chars:', data.substring(0, 500));
  });
});

req.on('error', (e) => {
  console.error('Error:', e.message);
});

req.end();
