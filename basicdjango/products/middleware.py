import time
class Middelware_custome:
  def __init__(self,get_response):
    self.get_response = get_response
  def __call__(self,request):
    start_time = time.perf_counter()
    response = self.get_response(request)
    end_time = time.perf_counter()
    total_time = end_time - start_time
    print(f"The time take to complete your request is {total_time}")
    return response