"""Add a payload: python add_payload.py https://github.com/author/repo"""
import json
import os
import re
import subprocess
import sys
import urllib.error

import update_payloads as u

CATEGORIES = ['System & Jailbreak', 'Loaders', 'Games', 'Files & Saves',
              'Networking & Servers', 'Monitoring & Debugging', 'Utilities & Tools']


# In GitHub Actions there is no keyboard: values come from the form.
AUTO = os.environ.get('GITHUB_ACTIONS') == 'true'


def ask(label, default):
    if AUTO:
        return default
    return input(f'{label} [{default}]: ').strip() or default


def choose(title, options, default):
    print(f'\n{title}')
    for number, option in enumerate(options, 1):
        print(f'  {number}. {option}')
    while True:
        answer = ask('Number', options.index(default) + 1)
        if str(answer).isdigit() and 1 <= int(answer) <= len(options):
            return options[int(answer) - 1]


def pattern_for(name):
    """Regex for this file name that still matches when the version changes."""
    return '^' + re.sub(r'\d+(?:\\\.\d+)*', lambda _: r'[0-9.]+', re.escape(name)) + '$'


def git(*args):
    subprocess.run(['git', *args], check=True)


def main():
    url = (sys.argv[1] if len(sys.argv) > 1 else input('Repository URL: ')).strip().rstrip('/')
    if not u.parse_repo(url):
        raise SystemExit('Not a repository URL.')
    git('pull', '--ff-only')  # the workflow commits to the repository too
    if u.repo_key(url) in u.load_own():
        raise SystemExit('This repository is already in sources/payloads.toml.')
    _, _, repo = u.parse_repo(url)
    fields = {}

    try:
        try:
            release = u.get_release({'url': url})
        except urllib.error.HTTPError as error:
            if error.code != 404:
                raise
            fields['track_prerelease'] = True
            release = u.get_release({'url': url, **fields})
        assets = release.get('assets') or []
        best = u.pick_asset(assets)  # fails if there is no .elf
        elves = [a['name'] for a in assets if a['name'].lower().endswith('.elf')]
        name = best['name']
        wanted = os.environ.get('PAYLOAD_ASSET')
        if wanted:
            name = u.pick_asset(assets, pattern_for(wanted))['name']
            fields['asset_pattern'] = pattern_for(name)
        elif len(elves) > 1:
            if AUTO:
                print('Several .elf files:', ', '.join(elves), '- picked', name)
            name = choose('Which .elf file?', elves, name)
            fields['asset_pattern'] = pattern_for(name)
        asset = u.pick_asset(assets, fields.get('asset_pattern'))
        print(f"\nRelease {release['tag_name']}: checking {asset['name']}...")
        u.checksum_for(asset, {})  # downloads it and checks it really is an ELF
        description = u.get_description({'url': url})
    except (u.SourceError, OSError) as error:
        raise SystemExit(f'Cannot add this payload: {error}')

    fields['id'] = u.payload_id(repo)
    if any(p['id'] == fields['id'] for p in u.load_catalog()):
        fields['id'] = u.payload_id(f'{repo}-{u.parse_repo(url)[1]}')
    fields['name'] = ask('Name', os.environ.get('PAYLOAD_NAME') or repo)
    fields['description'] = ask('Description', description or repo)
    fields['category'] = choose('Category', CATEGORIES,
                                os.environ.get('PAYLOAD_CATEGORY') or 'Utilities & Tools')
    icon = ask("Icon URL (empty = author's avatar)", '')
    if icon:
        fields['icon'] = icon

    block = f'\n[{json.dumps(url)}]\n' + ''.join(
        f'{key} = {json.dumps(value, ensure_ascii=False)}\n' for key, value in fields.items())
    print(block)
    if ask('Add and publish? (y/n)', 'y').lower() != 'y':
        raise SystemExit('Nothing changed.')

    before = u.PAYLOADS_FILE.read_text(encoding='utf-8')
    u.PAYLOADS_FILE.write_text(before.rstrip('\n') + '\n' + block, encoding='utf-8')
    try:
        u.load_own()
    except (SystemExit, ValueError):
        u.PAYLOADS_FILE.write_text(before, encoding='utf-8')
        raise
    git('add', str(u.PAYLOADS_FILE))
    git('commit', '-m', f"Add {fields['name']}", '--', str(u.PAYLOADS_FILE))
    git('push')
    print('Done. The GitHub workflow will now update the catalog and the page.')


if __name__ == '__main__':
    main()
