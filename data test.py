from roboflow import Roboflow

rf = Roboflow(api_key="SocLa5g61kmz2ZNptO4s")
project = rf.workspace("anushka-devruwan").project("damaged-windows")
dataset = project.version(1).download("coco")  # أو "yolov5"