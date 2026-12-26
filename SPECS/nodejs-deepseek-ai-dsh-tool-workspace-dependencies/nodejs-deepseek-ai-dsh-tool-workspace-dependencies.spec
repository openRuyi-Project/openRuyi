# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-tool-workspace-dependencies
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        The load_workspace_dependencies tool: absolute paths into a bundled Python, Node.js, and pnpm payload
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:336c2709d811ef0438850ebcdf13dcf471d74041de2e606785d9e838ab4f2d6c
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-tool-workspace-dependencies/-/dsh-tool-workspace-dependencies-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-tool-workspace-dependencies) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
The load_workspace_dependencies tool: absolute paths into a bundled Python, Node.js, and pnpm payload

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-tool-workspace-dependencies/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-tool-workspace-dependencies/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-tool-workspace-dependencies

%changelog
%autochangelog
