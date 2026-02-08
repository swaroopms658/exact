const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const path = require('path');

const app = express();
const PORT = 3000;

// Middleware
app.use(cors());
app.use(bodyParser.json());
app.use(express.static(path.join(__dirname, 'public')));

// API Endpoint
app.post('/greet', (req, res) => {
    const { name } = req.body;
    if (name) {
        res.json({ message: `Hello ${name}` });
    } else {
        res.status(400).json({ error: 'Name is required' });
    }
});

app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});
