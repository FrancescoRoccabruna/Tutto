# antolini obedge: controller.py

DEBUG = True

obedge = vars().get("obedge", None)
params = obedge.share.input.get("args", [None]*2)

# ---------------------------------------------------------------------------------------------------- #

import datetime, math

def sanitize(elem):
    """
        Sanitize element so that it looks recursively inside dictionaries and lists by:
        - changing possible values "nan" to "None"
          (additional changes may be added using more "elif" statements)

        NOTE: "nan" appears not to be correctly handled in sendind data to server and breaks string<->json conversion
    """
    result = elem
    try:
        try:
            isnan = math.isnan(elem)
        except:
            isnan = False
        # #endtry
        if isinstance(elem, dict):
            for k,v in elem.items():
                elem[k] = sanitize(v)
            # #endfor
        elif isinstance(elem, list):
            tmp = []
            for v in elem:
                tmp.append(sanitize(v))
            # #endfor
        elif isnan:
            elem = None
        else:
            pass
        # #endif
        result = elem
    except:
        pass
    # #endif
    return result
# #enddef

# ---------------------------------------------------------------------------------------------------- #

if len(params) == 3:

    NAME  = params[0]       # controller's name
    UNITS = params[1] or "" # list of units (integers - ids of units - comma separated)
    DELAY = params[2] or 10 # delay

    sensors = {}
    units   = UNITS.split(",")
    delay   = int(DELAY)

    for unit in units:
        uid    = int(unit)
        name   = f"sensor{str(uid).zfill(3)}"
        device = obedge.modbus.device("Schneider", "iEM3255", uid)
        sensors[name] = device
    # #endfor unit

    if DEBUG: print(f"[controller.py] {sensors}")

    def task(*args, **kwargs):
        now = datetime.datetime.now()
        all = {NAME: {}}
        for name,device in sensors.items():
            try:
                res = device.info()
            except Exception as e:
                print(f"??? {e}")
            # #endtry
            all[NAME][name] = res
        # #endfor
        data = sanitize(all)
        if DEBUG: print(f'\n[{now.strftime("%Y-%m-%d %H:%M:%S")}]\n{data}\n\n') # DEBUG
        obedge.queue.feed(data)
        return True
    # #enddef task
    obedge.task.set(task, delay=delay)

else:
    import sys ; print("???", file=sys.stderr)
# #endif

# ---------------------------------------------------------------------------------------------------- #
