import { useState } from 'react'
import Dashboard from './pages/dashboard'
import './index.css'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>
    <Dashboard/> 
    </>
  )
}

export default App
