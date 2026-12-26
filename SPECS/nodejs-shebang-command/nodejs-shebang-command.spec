# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-shebang-command
Version:        2.0.0
Release:        %autorelease
Summary:        Get the command from a shebang
License:        MIT
URL:            kevva/shebang-command
VCS:            git:kevva/shebang-command.git
#!RemoteAsset:  sha256:bbf5f88ad890701e050408c8db24dc45ff3f71c7061f1dc735f2d39123f1884d
Source0:        https://registry.npmjs.org/shebang-command/-/shebang-command-2.0.0.tgz
Provides:       npm(shebang-command) = 2.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(shebang-regex) = 3.0.0
Requires:       npm(shebang-regex) = 3.0.0

%description
Get the command from a shebang

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/shebang-command/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/shebang-command/package.json

%files
%{_prefix}/lib/node_modules/shebang-command

%changelog
%autochangelog
