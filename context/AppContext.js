import { createContext, useContext, useState } from "react";

const AppContext = createContext(null);

export function AppProvider({ children }) {
  const [focusedContent, setFocusedContent] = useState("");

  return (
    <AppContext.Provider value={{ focusedContent, setFocusedContent }}>
      {children}
    </AppContext.Provider>
  );
}

export function useAppContext() {
  return useContext(AppContext);
}
