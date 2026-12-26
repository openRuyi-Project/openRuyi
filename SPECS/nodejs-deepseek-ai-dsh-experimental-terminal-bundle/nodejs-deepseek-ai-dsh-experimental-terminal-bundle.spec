# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-terminal-bundle
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Let the agent run long-lived commands in terminals you can watch in the sidebar.
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:5833d4f3bf815e64e2eeb185fd7203ec1f7ee7403b8d6c84424dce33f115546d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-terminal-bundle/-/dsh-experimental-terminal-bundle-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-terminal-bundle) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-tool-terminal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-terminal-panel) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-tool-terminal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-terminal-panel) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Let the agent run long-lived commands in terminals you can watch in the sidebar.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-terminal-bundle/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-terminal-bundle/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-terminal-bundle

%changelog
%autochangelog
