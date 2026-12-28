Private Sub SMNewSave(ByVal model As Object, ByVal fullPath As String)
    Dim ok As Boolean, errors As Long, warnings As Long, fs As Object
    SMRequire Not model Is Nothing, "Missing model."
    Set fs = CreateObject("Scripting.FileSystemObject")
    SMRequire Len(fullPath) > 0, "Missing destination."
    SMRequire Not fs.FileExists(fullPath), "File already exists: " & fullPath
    SMRequire fs.FolderExists(fs.GetParentFolderName(fullPath)), "Destination folder missing."
    model.ClearSelection2 True
    ok = model.Extension.SaveAs(fullPath, 0, 1, Nothing, errors, warnings)
    SMRequire ok And errors = 0, "Save failed: " & CStr(errors)
    SMRequire fs.FileExists(fullPath), "Output file not found."
    SMRequire fs.GetFile(fullPath).Size > 0, "Output file empty."
    If warnings <> 0 Then Debug.Print "Save warnings: " & CStr(warnings)
End Sub
