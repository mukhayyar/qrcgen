#!/usr/bin/env python
"""
Autogenerating a qrc file from the full contents
of one or more directory trees.
"""
import os
import argparse
import fnmatch
import re

def scan(directories, excludes):
    """
    Scan trees starting from a list of directories
    """
    excludes = excludes or []
    if excludes:
        excludes_pattern = r'|'.join([fnmatch.translate(x) for x in excludes])
    else:
        excludes_pattern = r'$.' # Fallback pattern that matches nothing

    dir_resources = {}

    for direc in directories:
        resources = []
        for path, dirs, files in os.walk(direc):
            for f in files:
                # Get the relative file path and convert Windows slashes to forward slashes for Qt
                filepath = os.path.relpath(os.path.join(path, f))
                filepath = filepath.replace(os.sep, '/')
                
                if not re.match(excludes_pattern, filepath):
                    resources.append(filepath)
        
        dir_resources[direc] = resources

    write_to_qrc(dir_resources)

def write_to_qrc(dir_resources):
    """
    Write to the Assets.qrc file under the root prefix
    """
    output_filename = 'Assets.qrc'
    
    with open(output_filename, 'w') as f:
        f.write('<RCC version="1.0">\n')
        
        for direc, resources in dir_resources.items():
            if not resources:
                continue # Skip if directory has no matching files
                
            f.write('    <qresource prefix="/">\n')
            for r in resources:
                f.write('        <file>%s</file>\n' % r)
            f.write('    </qresource>\n')
            
        f.write('</RCC>\n')
    
    print(f"Successfully generated {output_filename}")

def valid_path(string):
    """
    Check if the path entered is a valid one
    """
    if not os.path.isdir(string):
        msg = "%s is not a valid directory" % string
        raise argparse.ArgumentTypeError(msg)
    return string

if __name__=="__main__":
    parser = argparse.ArgumentParser(
        description='Generates Assets.qrc (Qt resource file) from all files in the given directory trees.',
        epilog='An Assets.qrc file will be generated in the current directory'
    )
    
    # Changed to accept one or more directories using nargs='+'
    parser.add_argument('directories', metavar='DIR',
        type=valid_path, nargs='+',
        help='One or more valid directory paths (e.g., ./Icons ./Images).')
        
    parser.add_argument('-e', '--exclude', action='append', metavar='exclude',
        type=str,
        help='Pattern(s) to exclude')

    args = parser.parse_args()
    scan(args.directories, args.exclude)