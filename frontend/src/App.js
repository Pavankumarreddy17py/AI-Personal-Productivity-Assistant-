import React, { useState } from 'react';
import axios from 'axios';
import './styles/App.css';

function App() {
  const [command, setCommand] = useState('');
  const [response, setResponse] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    const res = await axios.post('http://localhost:5000/command', { command });
    setResponse(res.data.response);
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>AI Personal Productivity Assistant</h1>
        <form onSubmit={handleSubmit}>
          <input
            type="text"
            value={command}
            onChange={(e) => setCommand(e.target.value)}
            placeholder="Enter your command"
          />
          <button type="submit">Send</button>
        </form>
        <p>Response: {response}</p>
      </header>
    </div>
  );
}

export default App;