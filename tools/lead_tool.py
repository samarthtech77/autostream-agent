def mock_lead_capture(name: str, email: str, platform: str) -> None:
    """
    Mock function to capture lead information.
    Must be called only after all fields are collected.
    """
    print(f"\n[TOOL EXECUTION]")
    print(f"🎉 Lead captured successfully:")
    print(f"Name: {name}")
    print(f"Email: {email}")
    print(f"Platform: {platform}\n")
