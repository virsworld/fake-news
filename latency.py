from matplotlib import pyplot as plt
from pathlib import Path
import time
import requests
import csv
import statistics

if __name__ == "__main__":
    BASE_URL = "http://fakenews-env.eba-kbpfng2i.us-east-2.elasticbeanstalk.com"
    csv_path = Path("latency.csv")
    num_requests = 100
    start_time = time.time()
    unit_tests = [
        "NASA announced that its Artemis II mission, which will send astronauts around the Moon for the first time in over 50 years, has been delayed until September 2026. Officials cited additional testing required for the Orion spacecraft’s life support systems as the reason for the postponement. The crew, which includes Canadian astronaut Jeremy Hansen, said they remain optimistic and are continuing extensive flight training at the Johnson Space Center.",
        "The Bank of England decided to hold interest rates steady at 5.25 percent for the third consecutive meeting, signaling cautious optimism that inflation is continuing to decline. Economists say the central bank wants to see more evidence of sustained progress before cutting rates. The announcement follows a modest fall in UK inflation to 3.1%, down from 3.4 percent in the previous month.",
        "Apple has reportedly announced that its next iPhone will include a built-in holographic projector capable of displaying 3D images in midair. According to the company’s CEO, the feature will allow users to conduct holographic video calls and play immersive games without any external hardware. Industry analysts predict this will “redefine mobile computing” and could launch as early as February 2026.",
        "Scientists in Switzerland have discovered a method to convert carbon dioxide directly into edible protein using a solar-powered reactor. The breakthrough allegedly allows the creation of 10 kilograms of food per hour from captured emissions. Researchers claim the process could “end world hunger within five years."
    ]
    
    all_latencies = []
    for i in range(len(unit_tests)):
        latencies = []
        for _ in range(num_requests):
            payload = {"message": f"{unit_tests[i]}"}
            try:
                start_time = time.time()
                response = requests.post(f"{BASE_URL}/predict", json=payload)
                end_time = time.time()
                latencies.append(end_time - start_time)
            except Exception as e:
                print(f"Error getting prediction for {i}th unit test: {e}")
        all_latencies.append(latencies)
    with open(csv_path, 'w', newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerows(all_latencies)
        
    avg_latencies = [statistics.mean(lat) for lat in all_latencies]
    overlall_avg = statistics.mean(avg_latencies)
    print(f"Overall Average: {overlall_avg:2f} seconds")
    
    plt.figure(figsize=(8, 5))
    plt.boxplot(all_latencies, labels=[f"Test {i+1}" for i in range(len(unit_tests))])
    plt.title("Latency Distribution per Test")
    plt.xlabel("Test Case")
    plt.ylabel("Latency (seconds)")
    plt.show()