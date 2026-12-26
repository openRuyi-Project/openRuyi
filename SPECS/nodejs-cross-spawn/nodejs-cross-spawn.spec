# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-cross-spawn
Version:        7.1.2
Release:        %autorelease
Summary:        Cross platform child_process#spawn and child_process#spawnSync
License:        MIT
URL:            https://github.com/github.com:moxystudio/node-cross-spawn
VCS:            git:https://github.com/github.com:moxystudio/node-cross-spawn.git
#!RemoteAsset:  sha256:723f41803fc03b8641605fe671b6d51fac1a97a41a2c4ab9cda10dfac7e02562
Source0:        https://registry.npmjs.org/cross-spawn/-/cross-spawn-7.1.2.tgz
Provides:       npm(cross-spawn) = 7.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(path-key) = 3.1.1
BuildRequires:  npm(shebang-command) = 2.0.0
BuildRequires:  npm(which) = 2.0.2
Requires:       npm(path-key) = 3.1.1
Requires:       npm(shebang-command) = 2.0.0
Requires:       npm(which) = 2.0.2

%description
Cross platform child_process#spawn and child_process#spawnSync

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/cross-spawn/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/cross-spawn/node_modules
ln -s %{_prefix}/lib/node_modules/path-key-3.1.1 %{buildroot}%{_prefix}/lib/node_modules/cross-spawn/node_modules/path-key

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/cross-spawn/package.json

%files
%{_prefix}/lib/node_modules/cross-spawn

%changelog
%autochangelog
