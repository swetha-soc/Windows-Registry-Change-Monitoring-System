from registry_alert_generator import CHECKS, create_alert

print("REGISTRY ALERT TEST")
print("=" * 40)

test_item = CHECKS[0]

print("\n1. Positive Alert Test")
alert = create_alert(test_item, test_item["suspicious_value"])

if alert:
    print("PASS: Alert generated successfully")
    print("Category:", alert["category"])
    print("Severity:", alert["severity"])
else:
    print("FAIL: Alert not generated")

print("\n2. Normal Value Test")
normal_alert = create_alert(test_item, 0)

if normal_alert is None:
    print("PASS: Normal value did not generate an alert")
else:
    print("FAIL: False alert generated")

print("\nAlert logic testing completed")
print("=" * 40)
