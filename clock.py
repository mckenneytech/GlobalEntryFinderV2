from apscheduler.schedulers.blocking import BlockingScheduler

sched = BlockingScheduler()

@sched.scheduled_job('interval', minutes=10)
def check_for_new_appointments():
    print('This job is run every three minutes.')

sched.start()
