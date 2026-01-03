#!/usr/bin/env python3
import argparse
import re
import sys

def update_formula(args):
    with open(args.formula_path, 'r') as f:
        content = f.read()

    # Update homepage (global)
    # content = re.sub(r'homepage ".*"', f'homepage "https://github.com/{args.repo}"', content)

    # Update version (global)
    content = re.sub(r'version ".*"', f'version "{args.version}"', content)

    # Helper function to update block
    def update_block(platform_os, arch, filename, sha, current_content):
        if not filename or not sha:
            return current_content

        # This regex looks for on_macos/on_linux blocks, then nested on_arm/on_intel blocks

        os_block_start = r'on_' + platform_os + r' do'
        arch_block_start = r'on_' + arch + r' do'

        # Find the OS block start
        os_match = re.search(os_block_start, current_content)
        if not os_match:
            print(f"Warning: Could not find block for {platform_os}")
            return current_content

        # Pattern:
        # on_macos do
        #   ...
        #   on_arm do
        #     url "..."
        #     sha256 "..."
        #   end

        # We can construct a specific regex for the target nested block.
        # Note: '.*?' with DOTALL matches across lines.

        pattern = (
            f'({os_block_start}.*?{arch_block_start}.*?)' # Capture preamble up to arch block
            f'(url ".*?")'                                 # Capture url line
            f'(.*?)'                                       # Capture space between
            f'(sha256 ".*?")'                              # Capture sha256 line
        )

        new_url = f'url "https://github.com/{args.repo}/releases/download/v{args.version}/{filename}"'
        new_sha = f'sha256 "{sha}"'

        # Function to perform replacement
        def replace_func(match):
            return f'{match.group(1)}{new_url}{match.group(3)}{new_sha}'

        return re.sub(pattern, replace_func, current_content, flags=re.DOTALL)

    content = update_block('macos', 'arm', args.macos_arm64_file, args.macos_arm64_sha, content)
    content = update_block('macos', 'intel', args.macos_intel_file, args.macos_intel_sha, content)
    content = update_block('linux', 'arm', args.linux_arm64_file, args.linux_arm64_sha, content)
    content = update_block('linux', 'intel', args.linux_intel_file, args.linux_intel_sha, content)

    with open(args.formula_path, 'w') as f:
        f.write(content)

    print(f"Updated {args.formula_path} to version {args.version}")

def main():
    parser = argparse.ArgumentParser(description='Update Homebrew Formula')
    parser.add_argument('formula_path', help='Path to the formula file')
    parser.add_argument('--version', required=True, help='New version')
    parser.add_argument('--repo', required=True, help='GitHub repository (Owner/Repo)')

    parser.add_argument('--macos-arm64-file', help='Filename for MacOS ARM64')
    parser.add_argument('--macos-arm64-sha', help='SHA256 for MacOS ARM64')

    parser.add_argument('--macos-intel-file', help='Filename for MacOS Intel')
    parser.add_argument('--macos-intel-sha', help='SHA256 for MacOS Intel')

    parser.add_argument('--linux-arm64-file', help='Filename for Linux ARM64')
    parser.add_argument('--linux-arm64-sha', help='SHA256 for Linux ARM64')

    parser.add_argument('--linux-intel-file', help='Filename for Linux Intel')
    parser.add_argument('--linux-intel-sha', help='SHA256 for Linux Intel')

    args = parser.parse_args()
    update_formula(args)

if __name__ == '__main__':
    main()
