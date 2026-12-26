# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-fontkit
Version:        2.0.4
Release:        %autorelease
Summary:        An advanced font engine for Node and the browser
License:        MIT
URL:            https://github.com/foliojs/fontkit
VCS:            git:https://github.com/foliojs/fontkit.git
#!RemoteAsset:  sha256:b7c06c05f19e00182ceeff4e32e572a51246a19fb87c0659583c3532ed7e2515
Source0:        https://registry.npmjs.org/fontkit/-/fontkit-2.0.4.tgz
Provides:       npm(fontkit) = 2.0.4
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@swc/helpers) = 0.5.24
BuildRequires:  npm(brotli) = 1.3.3
BuildRequires:  npm(clone) = 2.1.2
BuildRequires:  npm(dfa) = 1.2.0
BuildRequires:  npm(fast-deep-equal) = 3.1.3
BuildRequires:  npm(restructure) = 3.0.2
BuildRequires:  npm(tiny-inflate) = 1.0.3
BuildRequires:  npm(unicode-properties) = 1.4.1
BuildRequires:  npm(unicode-trie) = 2.0.0
Requires:       npm(@swc/helpers) = 0.5.24
Requires:       npm(brotli) = 1.3.3
Requires:       npm(clone) = 2.1.2
Requires:       npm(dfa) = 1.2.0
Requires:       npm(fast-deep-equal) = 3.1.3
Requires:       npm(restructure) = 3.0.2
Requires:       npm(tiny-inflate) = 1.0.3
Requires:       npm(unicode-properties) = 1.4.1
Requires:       npm(unicode-trie) = 2.0.0

%description
An advanced font engine for Node and the browser

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/fontkit/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/fontkit/package.json

%files
%{_prefix}/lib/node_modules/fontkit

%changelog
%autochangelog
