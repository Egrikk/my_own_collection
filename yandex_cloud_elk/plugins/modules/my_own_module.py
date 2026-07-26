#!/usr/bin/python

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Module for creating text files

version_added: "1.0.0"

description: This module creates a text file on remote host with specified path and content.

options:
    path:
        description: Path to the file to be created on remote host
        required: true
        type: str
    content:
        description: Content to be written to the file
        required: true
        type: str

extends_documentation_fragment:
    - my_own_namespace.yandex_cloud_elk.my_doc_fragment_name

author:
    - Your Name (@yourGitHubHandle)
'''

EXAMPLES = r'''
# Create a file with content
- name: Create test file
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/test.txt
    content: "Hello from custom module!"

# Create another file
- name: Create config file
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /etc/myapp/config.txt
    content: "configuration data"
'''

RETURN = r'''
path:
    description: Path to the created file
    type: str
    returned: always
    sample: '/tmp/test.txt'
content:
    description: Content written to the file
    type: str
    returned: always
    sample: 'Hello from custom module!'
message:
    description: Status message
    type: str
    returned: always
    sample: 'File created successfully'
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    result = dict(
        changed=False,
        path='',
        content='',
        message=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    if module.check_mode:
        module.exit_json(**result)

    result['path'] = module.params['path']
    result['content'] = module.params['content']
    
    # Check if file exists and has the same content
    file_exists = os.path.exists(module.params['path'])
    if file_exists:
        with open(module.params['path'], 'r') as f:
            existing_content = f.read()
        if existing_content == module.params['content']:
            result['changed'] = False
            result['message'] = 'File already exists with the same content'
            module.exit_json(**result)
    
    # Create directory if it doesn't exist
    directory = os.path.dirname(module.params['path'])
    if directory and not os.path.exists(directory):
        try:
            os.makedirs(directory)
        except OSError as e:
            module.fail_json(msg=f'Failed to create directory {directory}: {str(e)}', **result)
    
    # Write content to file
    try:
        with open(module.params['path'], 'w') as f:
            f.write(module.params['content'])
        result['changed'] = True
        result['message'] = 'File created/updated successfully'
    except Exception as e:
        module.fail_json(msg=f'Failed to write file: {str(e)}', **result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
