
"""
Level 2 Coding Challenge - Assignment 2

Ajar Dahal 7/14/2025

"""
import threading
import time
import random
from queue import Queue
from typing import List, Union


class ProducerConsumerDemo:
    def __init__(self, source_capacity: int = 20):

        self.source_capacity = source_capacity
        self.queue_capacity = source_capacity // 2
        
        self.source_container = self._create_source_container()
        
        self.destination_container = []
        
        self.queue = Queue(maxsize=self.queue_capacity)
        
        # Synchronization primitives
        self.lock = threading.Lock()
        self.queue_not_empty = threading.Condition(self.lock)
        self.queue_not_full = threading.Condition(self.lock)
        
        self.produced_count = 0
        self.consumed_count = 0
        
        print(f"Initialized Producer-Consumer Demo:")
        print(f"  Source container capacity: {self.source_capacity}")
        print(f"  Queue capacity: {self.queue_capacity}")
        print(f"  Source data: {self.source_container}")
    
    def _create_source_container(self) -> List[Union[int, float]]:
 
        container = []
        for i in range(self.source_capacity):
            if i % 3 == 0:
                #integers
                container.append(random.randint(1, 100))
            elif i % 3 == 1:
                # doubles
                container.append(round(random.uniform(1.0, 100.0), 2))
            else:
                #more integers
                container.append(random.randint(50, 200))
        
        return container
    
    def producer(self):
    
        print("Producer started")
        
        for item in self.source_container:
            with self.queue_not_full:
                
                while self.queue.qsize() >= self.queue_capacity:
                    print(f"Queue full ({self.queue.qsize()}/{self.queue_capacity}), producer waiting...")
                    self.queue_not_full.wait()
                
                self.queue.put(item)
                self.produced_count += 1
                print(f"Producer produced: {item} (queue size: {self.queue.qsize()})")
                
                # Notify consumer that queue is not empty
                self.queue_not_empty.notify()
                
                # Simulate some processing time
                time.sleep(0.1)
        
        print("Producer finished producing all items")
    
    def consumer(self):

        print("Consumer started")
        
        while self.consumed_count < len(self.source_container):
            with self.queue_not_empty:
                
                while self.queue.empty() and self.consumed_count < len(self.source_container):
                    if self.consumed_count >= len(self.source_container):
                        break
                    print(f"Queue empty, consumer waiting...")
                    self.queue_not_empty.wait()
                
                if not self.queue.empty():
                    
                    item = self.queue.get()
                    self.destination_container.append(item)
                    self.consumed_count += 1
                    print(f"Consumer consumed: {item} (consumed: {self.consumed_count}/{len(self.source_container)})")
                    
                    
                    self.queue_not_full.notify()
                    
                    # Simulate some processing time
                    time.sleep(0.15)
        
        print("Consumer finished consuming all items")
    
    def run_demo(self):

        print("\n" + "="*60)
        print("STARTING PRODUCER-CONSUMER DEMO")
        print("="*60)
        
        # Create and start threads
        producer_thread = threading.Thread(target=self.producer, name="Producer")
        consumer_thread = threading.Thread(target=self.consumer, name="Consumer")
        
        start_time = time.time()
        
        producer_thread.start()
        consumer_thread.start()
        
        # Wait for both threads to complete
        producer_thread.join()
        consumer_thread.join()
        
        end_time = time.time()
        
        print(f"\nTotal execution time: {end_time - start_time:.2f} seconds")
        self._run_test()
    
    def _run_test(self):

        print("\n" + "="*60)
        print("RUNNING VERIFICATION TEST")
        print("="*60)
        
        # Test 1 - Check if all items were transferred
        print(f"Source container size: {len(self.source_container)}")
        print(f"Destination container size: {len(self.destination_container)}")
        print(f"Items produced: {self.produced_count}")
        print(f"Items consumed: {self.consumed_count}")
        
        success = True
        
        
        if len(self.source_container) == len(self.destination_container):
            print("Size test PASSED: Source and destination have same number of items")
        else:
            print("Size test FAILED: Source and destination have different sizes")
            success = False
        
        
        source_sorted = sorted(self.source_container)
        dest_sorted = sorted(self.destination_container)
        
        if source_sorted == dest_sorted:
            print("Content test PASSED: All items from source are present in destination")
        else:
            print("Content test FAILED: Items missing or different")
            print(f"   Source: {source_sorted}")
            print(f"   Destination: {dest_sorted}")
            success = False
        
        
        source_types = [type(x).__name__ for x in self.source_container]
        dest_types = [type(x).__name__ for x in self.destination_container]
        
        if sorted(source_types) == sorted(dest_types):
            print("Type preservation test PASSED: Data types preserved")
        else:
            print("Type preservation test FAILED: Data types not preserved")
            success = False
        
        
        if self.queue.empty():
            print("Queue state test PASSED: Queue is empty after processing")
        else:
            print("Queue state test FAILED: Queue not empty after processing")
            success = False
        
        print("\n" + "="*60)
        if success:
            print("ALL TESTS PASSED! Producer-Consumer implementation successful!")
        else:
            print("SOME TESTS FAILED! Check the implementation.")
        print("="*60)
        
        return success

def main():

    print("Level 2 Coding Challenge - Assignment 2")
    
    demo = ProducerConsumerDemo(source_capacity=20)
    demo.run_demo()

    #i should do a test with a larger dataset
    print("\n" + "="*80)
    print("ADDITIONAL DEMO: Larger dataset")
    print("="*80)
    
    large_demo = ProducerConsumerDemo(source_capacity=50)
    large_demo.run_demo()

if __name__ == "__main__":
    main()
