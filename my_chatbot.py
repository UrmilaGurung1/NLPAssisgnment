import re
from chatbot_base import ChatbotBase

class MyChatbot(ChatbotBase):
    def __init__(self, name="ReconBot Pro"):
        super().__init__(name)
        del self.conversation_is_active
        self.is_running = True
        
        self.current_context = None 
        
        self.vuln_patterns = {
            "xss": r"(reflect|script|popup|alert|xss|cross-site)",
            "sqli": r"(sql|database|syntax|error|quote|blind)",
            "hardware": r"(arduino|serial|port|uart|jtag|baud)",
            "idor": r"(id|parameter|user_id|unauthorized|profile)" 
        }

    def conversation_is_active(self):
        return self.is_running

    def greeting(self):
        print(f"\n[{self.name} Initialized] - Advanced Threat Modeling Online.")
        print("Describe web/hardware symptoms, or ask follow-up questions like 'what is the payload?'")
        print("Type 'quit' to exit.")
        print("-" * 60)

    def farewell(self):
        print(f"\n[{self.name} Shutting down] - Happy hacking, and stay ethical!")

    def process_input(self, user_input):
        text = user_input.lower()
        
        if text in ['quit', 'exit', 'stop', 'bye']:
            self.is_running = False
            return "quit"
            
        if "how" in text or "test" in text or "payload" in text or "exploit?" or "yes" in text:
            if self.current_context:
                return f"followup_{self.current_context}"
            else:
                return "no_context"

        for vuln, pattern in self.vuln_patterns.items():
            if re.search(pattern, text):
                self.current_context = vuln 
                return vuln                
                
        return "unknown"

    def generate_response(self, processed_input):
        if processed_input == "quit":
            return "Ending session..."
            
        elif processed_input == "xss":
            return "\n[!] Potential Cross-Site Scripting (XSS) detected.\n> Next step: Do you want to know how to test this with a payload?"
            
        elif processed_input == "sqli":
            return "\n[!] Potential SQL Injection (SQLi) detected.\n> Next step: Do you want to know how to test this?"
            
        elif processed_input == "hardware":
            return "\n[!] Potential Hardware Interfacing risk detected.\n> Next step: Do you want to know what to test next?"
            
        elif processed_input == "idor":
            return "\n[!] Potential Insecure Direct Object Reference (IDOR) detected.\n> Next step: Do you want to know how to verify this?"
            
        elif processed_input == "followup_xss":
            return "\n[*] XSS Payload: Try injecting `<script>alert(document.domain)</script>` into the input field to see if it executes."
            
        elif processed_input == "followup_sqli":
            return "\n[*] SQLi Payload: Try appending `' OR 1=1 --` to the URL parameter to see if you can bypass authentication."
            
        elif processed_input == "followup_hardware":
            return "\n[*] Hardware Test: Connect via UART/Serial. Try setting the baud rate to 115200 and press ENTER to see if you get a root shell."
            
        elif processed_input == "followup_idor":
            return "\n[*] IDOR Test: Change the 'id=' parameter in the URL from your ID to another user's ID (e.g., id=5 to id=6) and see if you gain access."
            
        elif processed_input == "no_context":
            return "\n[-] You asked for a payload/test, but you haven't given me a symptom yet! What are you seeing?"
            
        else:
            return "\n[-] I couldn't map that symptom to a specific vulnerability. Please provide more details."