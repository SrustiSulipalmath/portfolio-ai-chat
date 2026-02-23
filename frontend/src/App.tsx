import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { AnimatePresence } from 'framer-motion';
import { Helmet } from 'react-helmet-async';

// Layout Components
import Layout from './components/layout/Layout';

// Pages
import Home from './pages/Home';
import About from './pages/About';
import Projects from './pages/Projects';
import Chat from './pages/Chat';
import Contact from './pages/Contact';
import NotFound from './pages/NotFound';

// Context
import { useTheme } from './hooks/useTheme';

const App: React.FC = () => {
  const { theme } = useTheme();

  React.useEffect(() => {
    document.documentElement.classList.toggle('dark', theme === 'dark');
  }, [theme]);

  return (
    <>
      <Helmet>
        <title>John Doe | AI Portfolio</title>
        <meta name="description" content="Interactive portfolio with AI-powered resume chat" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
      </Helmet>

      <Router>
        <Layout>
          <AnimatePresence mode="wait">
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/about" element={<About />} />
              <Route path="/projects" element={<Projects />} />
              <Route path="/chat" element={<Chat />} />
              <Route path="/contact" element={<Contact />} />
              <Route path="*" element={<NotFound />} />
            </Routes>
          </AnimatePresence>
        </Layout>
      </Router>
    </>
  );
};

export default App;