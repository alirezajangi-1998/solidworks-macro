Private Function SMDrivingDimension(ByVal displayDim As Object, ByVal dimensionName As String) As Object
    Dim d As Object
    Const DRIVING As Long = 2
    SMRequire Not displayDim Is Nothing, "Cannot create dimension: " & dimensionName
    Set d = displayDim.GetDimension2(0)
    SMRequire Not d Is Nothing, "Cannot get native dimension: " & dimensionName
    SMRequire d.DrivenState = DRIVING, "Not a driving dimension: " & dimensionName
    d.Name = dimensionName
    Set SMDrivingDimension = d
End Function

Private Sub SMRequireFullyDefined(ByVal sketch As Object)
    Const FULLY_CONSTRAINED As Long = 3
    SMRequire Not sketch Is Nothing, "Missing sketch."
    SMRequire sketch.GetConstrainedStatus = FULLY_CONSTRAINED, _
        "Sketch is not fully constrained. Status: " & CStr(sketch.GetConstrainedStatus)
End Sub
