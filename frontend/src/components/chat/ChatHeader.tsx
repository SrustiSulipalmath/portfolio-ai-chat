import React from 'react';
import { Bot, Trash2, Download } from 'lucide-react';

interface ChatHeaderProps {
  sessionId: string;
  onClearChat: () => void;
  onExportChat: () => void;
  messageCount: number;
}

const ChatHeader: React.FC<ChatHeaderProps> = ({
  sessionId,
  onClearChat,
  onExportChat,
  messageCount
}) => {
  return (
    <div className="gradient-bg p-4 flex justify-between items-center">
      <div className="flex items-center gap-3">
        <div className="w-10 h-10 bg-white/20 rounded-lg flex items-center justify-center">
          <Bot className="text-white" size={24} />
        </div>
        <div>
          <h2 className="text-white font-semibold">Resume AI Assistant</h2>
          <div className="flex items-center gap-2 text-white/80 text-sm">
            <span>Session: {sessionId.slice(0, 8)}...</span>
            <span>•</span>
            <span>{messageCount} messages</span>
          </div>
        </div>
      </div>
      <div className="flex gap-2">
        <button
          onClick={onExportChat}
          className="p-2 hover:bg-white/20 rounded-lg transition"
          title="Export chat"
        >
          <Download className="text-white" size={20} />
        </button>
        <button
          onClick={onClearChat}
          className="p-2 hover:bg-white/20 rounded-lg transition"
          title="Clear chat"
        >
          <Trash2 className="text-white" size={20} />
        </button>
      </div>
    </div>
  );
};

export default ChatHeader;