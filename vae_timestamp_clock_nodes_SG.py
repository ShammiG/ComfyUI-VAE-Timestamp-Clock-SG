import time

# ANSI color code for orange (RGB: 255, 165, 0)
ORANGE = '\033[38;2;255;165;0m'
RESET = '\033[0m'

# Global dictionary to store timestamps across nodes
vae_timing_storage = {}

def format_time_readable(seconds):

    total_seconds = int(seconds)
    minutes = total_seconds // 60
    secs = total_seconds % 60
    
    if minutes > 0:
        return f"{minutes} minutes and {secs} seconds"
    else:
        return f"{secs} seconds"


class VAEClockStartSG:
    """
    Node that captures timestamp when VAE processing begins (latent input).
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "latent": ("LATENT",),
            }
        }
    
    RETURN_TYPES = ("LATENT",)
    FUNCTION = "start_Clock"
    CATEGORY = "utils/timing"
    OUTPUT_NODE = False

    def start_Clock(self, latent):
        # Generate unique ID based on current time
        Clock_id = f"vae_Clock_{id(latent['samples'])}"
        
        # Record start timestamp
        start_time = time.time()
        vae_timing_storage[Clock_id] = start_time
        
        # Print timestamp to console
        timestamp_str = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(start_time))
        print(f"🎞️[VAE Clock Start]🎞️  {timestamp_str} {RESET}")
        
        # Pass through latent data unchanged
        return (latent,)


class VAEClockStopSG:
    """
    Node that captures timestamp when VAE processing completes (image output)
    and calculates total processing time.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
            }
        }
    
    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "Stop_Clock"
    CATEGORY = "utils/timing"
    OUTPUT_NODE = False

    def Stop_Clock(self, image):
        # Record Stop timestamp
        Stop_time = time.time()
        
        # Try to find matching start time
        if vae_timing_storage:
            # Get the most recent Clock entry
            Clock_id = list(vae_timing_storage.keys())[-1]
            start_time = vae_timing_storage[Clock_id]
            
            # Calculate elapsed time
            elapsed_time = Stop_time - start_time
            
            # Format elapsed time as readable text
            time_formatted = format_time_readable(elapsed_time)
            
            # Print timestamp and elapsed time to console in orange
            timestamp_str = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(Stop_time))
            print(f"🎞️[VAE Clock Stop]🎞️  {timestamp_str}{RESET}")
            print(f"\033[93m🕒 Time Taken For VAE Only : {time_formatted}{RESET}\033[0m")
            
            # Clean up storage
            del vae_timing_storage[Clock_id]
        else:
            timestamp_str = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(Stop_time))
            print(f"{ORANGE}[VAE Clock Stop] Timestamp: {timestamp_str}{RESET}")
            print(f"{ORANGE}[VAE Clock] Warning: No start Clock found!{RESET}")
        
        # Pass through image data unchanged
        return (image,)


# Node registration mappings
NODE_CLASS_MAPPINGS = {
    "VAEClockStartSG": VAEClockStartSG,
    "VAEClockStopSG": VAEClockStopSG,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "VAEClockStartSG": "VAE Clock Start (Latent)-SG",
    "VAEClockStopSG": "VAE Clock Stop (Image)-SG",
}
