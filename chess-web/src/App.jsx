import { useState } from 'react';
import ChessGame from './components/ChessGame'
import LandingPage from './components/LandingPage'

function App() {
  const [hasStarted, setHasStarted] = useState(false);

  return (
    <div className="app-container">
      {!hasStarted ? (
         <LandingPage onStart={() => setHasStarted(true)} />
      ) : (
         <ChessGame />
      )}
    </div>
  )
}

export default App
