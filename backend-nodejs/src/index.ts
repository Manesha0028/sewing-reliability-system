import express, { Express } from 'express'
import cors from 'cors'
import dotenv from 'dotenv'

dotenv.config()

const app: Express = express()
const port = process.env.PORT || 8001

// Middleware
app.use(cors())
app.use(express.json())

// Routes
app.get('/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date() })
})

app.get('/api/machines', (req, res) => {
  res.json({ message: 'Machines endpoint', data: [] })
})

app.listen(port, () => {
  console.log(`[server]: Server is running at http://localhost:${port}`)
})
