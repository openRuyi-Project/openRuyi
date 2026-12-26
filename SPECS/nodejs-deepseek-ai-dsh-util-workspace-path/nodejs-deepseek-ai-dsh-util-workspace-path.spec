# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-util-workspace-path
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Browser-safe Workspace path and display helpers
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:7a9e44ae4c6b3ac2aa6935610b97f5c7f3c2e2744bea785e9dd3346398bedf4e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-util-workspace-path/-/dsh-util-workspace-path-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-util-workspace-path) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Browser-safe Workspace path and display helpers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-workspace-path/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-workspace-path/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-workspace-path

%changelog
%autochangelog
