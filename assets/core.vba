Private Sub SMRequire(ByVal condition As Boolean, ByVal explanation As String)
    If Not condition Then Err.Raise vbObjectError + 1500, "SolidWorksMacro", explanation
End Sub

Private Sub SMRequireDoc(ByVal model As Object, ByVal expectedType As Long)
    SMRequire Not model Is Nothing, "No active model."
    SMRequire model.GetType = expectedType, "Wrong document type."
End Sub

Private Sub SMRequireRebuild(ByVal model As Object)
    SMRequire Not model Is Nothing, "No model to rebuild."
    SMRequire CBool(model.ForceRebuild3(False)), "Rebuild failed."
End Sub
