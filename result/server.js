const express = require('express');
const { Pool } = require('pg');

const app = express();
const PORT = process.env.PORT || 4000;

const pool = new Pool({
  host: process.env.PGHOST || 'postgres',
  port: process.env.PGPORT || 5432,
  database: process.env.PGDATABASE || 'votes',
  user: process.env.PGUSER || 'postgres',
  password: process.env.PGPASSWORD || 'postgres'
});

app.get('/', async (req, res) => {
  try {
    const result = await pool.query(
      'SELECT vote, COUNT(*) AS count FROM votes GROUP BY vote'
    );

    res.json({
      service: 'Voting Result Service',
      status: 'Running',
      results: result.rows
    });
  } catch (error) {
    console.error('Database error:', error.message);
    res.status(503).json({
      service: 'Voting Result Service',
      status: 'Waiting for database'
    });
  }
});

app.listen(PORT, () => {
console.log("Result Service running on port ${PORT}");
});
