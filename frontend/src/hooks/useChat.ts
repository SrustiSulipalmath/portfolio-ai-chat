import { useState, useCallback } from 'react';
import axios from 'axios';
import toast from 'react-hot-toast';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

export const useChat = () => {
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string>(() => {
    return localStorage.getItem('chatSessionId') || `session_${Date.now()}`;
  });

  const sendMessage = useCallback(async (message: string) => {
    setIsLoading(true);
    try {
      const response = await axios.post(`${API_URL}/chat`, {
        message,
        session_id: sessionId
      });

      if (response.data.session_id) {
        setSessionId(response.data.session_id);
        localStorage.setItem('chatSessionId', response.data.session_id);
      }

      return response.data.response;
    } catch (error) {
      console.error('Chat error:', error);
      toast.error('Failed to get response. Please try again.');
      throw error;
    } finally {
      setIsLoading(false);
    }
  }, [sessionId]);

  const clearSession = useCallback(() => {
    const newId = `session_${Date.now()}`;
    setSessionId(newId);
    localStorage.setItem('chatSessionId', newId);
    toast.success('Chat session cleared');
  }, []);

  return {
    sendMessage,
    clearSession,
    sessionId,
    isLoading
  };
};