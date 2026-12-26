# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-unicode-trie
Version:        2.0.0
Release:        %autorelease
Summary:        Unicode Trie data structure for fast character metadata lookup, ported from ICU
License:        MIT
URL:            https://github.com/devongovett/unicode-trie
VCS:            git:https://github.com/devongovett/unicode-trie.git
#!RemoteAsset:  sha256:04c3c6059ed620df4a3f75b681ea0d0e8c68a5ec259c7232518a498579c06e90
Source0:        https://registry.npmjs.org/unicode-trie/-/unicode-trie-2.0.0.tgz
Provides:       npm(unicode-trie) = 2.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(pako) = 0.2.9
BuildRequires:  npm(tiny-inflate) = 1.0.3
Requires:       npm(pako) = 0.2.9
Requires:       npm(tiny-inflate) = 1.0.3

%description
Unicode Trie data structure for fast character metadata lookup, ported from ICU

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/unicode-trie/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/unicode-trie/package.json

%files
%{_prefix}/lib/node_modules/unicode-trie

%changelog
%autochangelog
