#!/usr/bin/env python3

import aws_cdk as cdk

from awsworkshop.awsworkshop_stack import AwsworkshopStack


app = cdk.App()
AwsworkshopStack(app, "AwsworkshopStack")

app.synth()
