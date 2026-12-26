# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-tar
Version:        7.5.24
Release:        %autorelease
Summary:        tar for node
License:        BlueOak-1.0.0
URL:            https://github.com/isaacs/node-tar
VCS:            git:https://github.com/isaacs/node-tar.git
#!RemoteAsset:  sha256:939f771342534dfad6c2372a7d47185db1d5f0bb3c395f86e8426617e4973520
Source0:        https://registry.npmjs.org/tar/-/tar-7.5.24.tgz
Provides:       npm(tar) = 7.5.24
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@isaacs/fs-minipass) = 4.0.1
BuildRequires:  npm(chownr) = 3.0.0
BuildRequires:  npm(minipass) = 7.1.3
BuildRequires:  npm(minizlib) = 3.1.0
BuildRequires:  npm(yallist) = 5.0.0
Requires:       npm(@isaacs/fs-minipass) = 4.0.1
Requires:       npm(chownr) = 3.0.0
Requires:       npm(minipass) = 7.1.3
Requires:       npm(minizlib) = 3.1.0
Requires:       npm(yallist) = 5.0.0

%description
tar for node

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/tar/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/tar/package.json

%files
%{_prefix}/lib/node_modules/tar

%changelog
%autochangelog
