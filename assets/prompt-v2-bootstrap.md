Predict(GenerateSlide(material, current_prompt -> body
    instructions='根据 Markdown 大纲和当前 prompt，生成 HTML body 片段'
    material = Field(annotation=str required=True json_schema_extra={'desc': 'Markdown 大纲内容', '__dspy_field_type': 'input', 'IS_TYPE_UNDEFINED': True, 'prefix': 'Material:'})
    current_prompt = Field(annotation=str required=True json_schema_extra={'desc': '当前的系统 prompt 规范', '__dspy_field_type': 'input', 'IS_TYPE_UNDEFINED': True, 'prefix': 'Current Prompt:'})
    body = Field(annotation=str required=True json_schema_extra={'desc': '生成的 HTML body 片段', '__dspy_field_type': 'output', 'IS_TYPE_UNDEFINED': True, 'prefix': 'Body:'})
))