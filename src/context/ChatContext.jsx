import { createContext, useState, useContext } from 'react';

// 1. Créer le Context (la "boîte commune")
const ChatContext = createContext();

// 2. Créer le Provider (le "gestionnaire" de la boîte)
export function ChatProvider({children}) {

    const [messages, setMessages] = useState([]);
    const [isLoading, setIsLoading] = useState(false);


    const sendMessage = (content) => {
        if (content.trim() === "") return;

        const userMessage = {
            role: 'user',
            content: content
        };

        setMessages(prev => [...prev, userMessage ]);
        setIsLoading(true);


        setTimeout(() => {
      const assistantMessage = {
        role: 'assistant',
        content: 'Réponse simulée par IA, bientôt ce sera Groq qui répondra !'
      };

      setMessages(prev => [...prev, assistantMessage]);
      setIsLoading(false);
    }, 1500);
  };

    const clearMessages = () => {
        setMessages([]);
    };

    const value = {
    messages,
    isLoading,
    sendMessage,
    clearMessages
  };
  
    return (
        <ChatContext.Provider value={value}>
            {children}
        </ChatContext.Provider>
    );
}

export function useChatContext() {
    const context = useContext(ChatContext);

    if (!context) {
        throw new Error('useChatContext doit être utilisé à l\'intérieur de ChatProvider');
    }

    return context;
}