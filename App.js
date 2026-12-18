import React, { useState } from "react";
import { BrowserRouter as Router, Routes, Route, Link } from "react-router-dom";
import Signup from "./components/Signup";
import Login from "./components/Login";
import Tasks from "./components/Tasks";
import { AppBar, Toolbar, Typography, Button } from "@mui/material";

function App() {
  const [token, setToken] = useState(null);

  return (
    <Router>
      <AppBar position="static" color="primary">
        <Toolbar>
          <Typography variant="h6" sx={{ flexGrow: 1 }}>
            🚀 Task Manager
          </Typography>
          <Button color="inherit" component={Link} to="/signup">SIGNUP</Button>
          <Button color="inherit" component={Link} to="/login">LOGIN</Button>
          <Button color="inherit" component={Link} to="/tasks">TASKS</Button>
        </Toolbar>
      </AppBar>

      <Routes>
        <Route path="/signup" element={<Signup />} />
        <Route path="/login" element={<Login setToken={setToken} />} />
        <Route
          path="/tasks"
          element={
            token ? (
              <Tasks token={token} />
            ) : (
              <Typography variant="h6" color="error" sx={{ m: 2 }}>
                ⚠️ Please login first to access tasks
              </Typography>
            )
          }
        />
      </Routes>
    </Router>
  );
}

export default App;
